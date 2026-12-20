"""Voice + soft UI sound effects -> final MP4.
usage: python3 -I mix.py <render_dir> <voice.mp3> <out.mp4> <video_end_s> <voice_end_s>
- voice normalised to -16 LUFS (true peak -1.5)
- cues from render_dir/cues.json; sounds are synthesised here (no downloaded audio, nothing copyrighted)
- after the voice ends (outro) pops/ticks/whooshes are raised so they are still heard
- no music: the creator adds trending audio from the Instagram/TikTok library"""
import json, subprocess, sys
import numpy as np
R, VOICE, OUT, END, VEND = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
sr = 48000
v = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',VOICE,'-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,dtype=np.float32)
mix = np.zeros(int(END*sr)+2*sr); mix[:len(v)] += v
rng = np.random.default_rng(7)
def env(n,a,d): t=np.arange(n)/sr; return np.minimum(1,t/a)*np.exp(-t/d)
def pop():
    n=int(.09*sr); t=np.arange(n)/sr; return np.sin(2*np.pi*np.cumsum(520+300*(t/.09))/sr)*env(n,.003,.025)
def tick():
    n=int(.03*sr); t=np.arange(n)/sr; return (np.sin(2*np.pi*2300*t)*.7+rng.standard_normal(n)*.3)*env(n,.0008,.006)
def key():
    n=int(.02*sr); return np.convolve(rng.standard_normal(n),np.ones(6)/6,'same')*env(n,.0005,.004)
def chime():
    n=int(1.1*sr); t=np.arange(n)/sr; return (np.sin(2*np.pi*880*t)+.6*np.sin(2*np.pi*1318.5*t))*env(n,.004,.35)
def whoosh():
    n=int(.85*sr); x=rng.standard_normal(n); y=np.zeros(n); s=0
    for i in range(n): s+=(.02+.18*np.sin(np.pi*i/n))*(x[i]-s); y[i]=s
    return y*np.sin(np.pi*np.arange(n)/n)**2
def sparkle():
    n=int(1.2*sr); t=np.arange(n)/sr; y=np.zeros(n)
    for k,f in enumerate([1318.5,1760,2093,2637]):
        i=int(k*.06*sr); tt=t[:n-i]; y[i:]+=np.sin(2*np.pi*f*tt)*np.exp(-tt/.28)*(.9-.15*k)
    return y
def riser():
    n=int(.7*sr); x=rng.standard_normal(n); y=np.zeros(n); s=0
    for i in range(n): s+=(.01+.25*(i/n)**2)*(x[i]-s); y[i]=s
    return y*(np.arange(n)/n)**2.2
def bell():
    n=int(2.4*sr); t=np.arange(n)/sr
    return (np.sin(2*np.pi*659.25*t)+.7*np.sin(2*np.pi*987.8*t)+.35*np.sin(2*np.pi*1318.5*t))*np.minimum(1,t/.01)*np.exp(-t/.8)
def thud():
    n=int(.45*sr); t=np.arange(n)/sr
    body=np.sin(2*np.pi*np.cumsum(110*np.exp(-t/.09)+48)/sr)*np.exp(-t/.16)
    click=np.convolve(rng.standard_normal(n),np.ones(4)/4,'same')*np.exp(-t/.008)*.5
    return body+click
LEVEL={'pop':-31,'tick':-30,'key':-40,'chime':-29,'whoosh':-31,'sparkle':-24,'riser':-27,'bell':-23,'thud':-24}   # dBFS peaks under a -16 LUFS voice
BOOST={'pop':9,'tick':10,'whoosh':6,'sparkle':7,'riser':9,'bell':9,'thud':6,'chime':6}                                                                       # extra dB once the voice has ended
lib={k:(lambda x:x/np.max(np.abs(x)))(f()) for k,f in [('pop',pop),('tick',tick),('key',key),('chime',chime),('whoosh',whoosh),('sparkle',sparkle),('riser',riser),('bell',bell),('thud',thud)]}
last={}
for t,k in json.load(open(f'{R}/cues.json')):
    if k not in lib: continue
    if k=='pop' and t-last.get(k,-9)<0.15: continue
    last[k]=t; g=LEVEL[k]+(BOOST.get(k,0) if t>=VEND else 0); i=int(max(0,t-0.02)*sr); x=lib[k]
    mix[i:i+len(x)] += x*10**(g/20)
mix=mix[:int(END*sr)].astype(np.float32); mix.tofile(f'{R}/mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/chunks.txt','-f','f32le','-ar',str(sr),'-ac','1','-i',f'{R}/mix.f32',
 '-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.85:level=false,aformat=channel_layouts=stereo','-c:a','aac','-b:a','256k','-ar',str(sr),
 '-movflags','+faststart','-shortest',OUT],check=True)
print('wrote',OUT)
