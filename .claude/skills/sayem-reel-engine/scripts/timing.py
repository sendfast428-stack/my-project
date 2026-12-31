"""Voice -> line and word timings + voice envelope.
usage: python3 -I timing.py <voice.mp3> <subtitle_script.txt> <out_dir>
writes <out_dir>/timings.json and <out_dir>/data.js (window.DATA) for the engine.
Lines are matched to the voice's pauses automatically (one script line = one or more spoken chunks).
Check the printed table; if a line is wrong, pass a manual map: --map '{"8":[7,8]}' (line -> segment indexes)."""
import json, re, subprocess, sys
import numpy as np
voice, script, out = sys.argv[1:4]
manual = json.loads(sys.argv[sys.argv.index('--map')+1]) if '--map' in sys.argv else {}
sr = 16000
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',voice,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,dtype=np.float32)
hop = sr//30; n = len(x)//hop
rms = np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)) for i in range(n)]); db = 20*np.log10(rms+1e-6)
env = np.convolve(np.clip((db+45)/35,0,1),np.ones(3)/3,'same')
# speech segments: split at quiet runs (< -45 dB RMS) of at least 0.18 s
quiet = db < -45; segs=[]; s=None; q=0
for i,v in enumerate(quiet):
    if not v:
        if s is None: s=i
        q=0
    else:
        q+=1
        if s is not None and q>=6: segs.append((s/30,(i-q+1)/30)); s=None
if s is not None: segs.append((s/30,n/30))
segs=[(a,b) for a,b in segs if b-a>0.12]
lines=[l for l in open(script,encoding='utf-8').read().split('\n') if l.strip()]
def w8(w): return len(re.sub(r'[^\w]','',w))+2
C=[sum(w8(w) for w in l.split()) for l in lines]; m,k=len(lines),len(segs)
if k<m: sys.exit(f'only {k} pauses-separated chunks for {m} lines: record with a short pause after every line')
# DP: split the k segments into m consecutive groups whose durations match the lines' lengths
D=[b-a for a,b in segs]; TD=sum(D); TC=sum(C); INF=1e18
cost=[[INF]*(k+1) for _ in range(m+1)]; back=[[0]*(k+1) for _ in range(m+1)]; cost[0][0]=0
for i in range(1,m+1):
    for j in range(i,k-(m-i)+1):
        for p in range(i-1,j):
            if cost[i-1][p]>=INF: continue
            c=cost[i-1][p]+(sum(D[p:j])/TD-C[i-1]/TC)**2
            if c<cost[i][j]: cost[i][j]=c; back[i][j]=p
L2S={}; j=k
for i in range(m,0,-1): p=back[i][j]; L2S[i]=list(range(p,j)); j=p
for key,v in manual.items(): L2S[int(key)]=v
def micro(a,b):
    fr=[i/30 for i in range(int(a*30),int(b*30)) if i<n and db[i]<-38]; gaps=[]; s=None; prev=None
    for t in fr:
        if s is None: s=t
        elif t-prev>0.04: gaps.append((s,prev+1/30)); s=t
        prev=t
    if s is not None: gaps.append((s,prev+1/30))
    return [g for g in gaps if g[1]-g[0]>=0.066 and g[0]>a+.1 and g[1]<b-.1]
res=[]
for li,text in enumerate(lines,1):
    words=text.split(); spans=[segs[i] for i in L2S[li]]
    chunks=[]; cur=[]
    for w in words:
        cur.append(w)
        if re.search(r'[,?!]$',w): chunks.append(cur); cur=[]
    if cur: chunks.append(cur)
    if len(spans)>1:
        tot=sum(w8(w) for w in words); groups=[[] for _ in spans]; acc=0
        segc=np.cumsum([b-a for a,b in spans])/sum(b-a for a,b in spans)
        for c in chunks:
            mid=(acc+sum(w8(w) for w in c)/2)/tot; kk=min(int(np.searchsorted(segc,mid)),len(spans)-1); groups[kk]+=c; acc+=sum(w8(w) for w in c)
        pieces=list(zip(spans,groups))
    else:
        a,b=spans[0]; g=micro(a,b); need=len(chunks)-1
        if need>0 and len(g)>=need:
            g=sorted(sorted(g,key=lambda z:z[0]-z[1])[:need]); bd=[a]+[z for p in g for z in p]+[b]
            pieces=[((bd[2*i],bd[2*i+1]),chunks[i]) for i in range(len(chunks))]
        else: pieces=[((a,b),words)]
    ws=[]
    for (a,b),grp in pieces:
        if not grp: continue
        W=[w8(w) for w in grp]; T=sum(W); t=a
        for w,wt in zip(grp,W): d=(b-a)*wt/T; ws.append([w,round(t,3),round(t+d,3)]); t+=d
    res.append({'n':li,'start':ws[0][1],'end':ws[-1][2],'words':ws})
data={'lines':res,'env':[round(float(v),3) for v in env],'voice_end':res[-1]['end'],'duration':round(n/30,3)}
json.dump(data,open(f'{out}/timings.json','w'),ensure_ascii=False,indent=0)
open(f'{out}/data.js','w',encoding='utf-8').write('window.DATA='+json.dumps(data,ensure_ascii=False)+';')
for l in res: print(f"{l['n']:>2}  {l['start']:6.2f}-{l['end']:6.2f}  {' '.join(w for w,_,_ in l['words'])[:70]}")
print('voice ends at',res[-1]['end'])
