"""Showcase audio: the finished reel's own audio delayed by T0, plus soft synthesized text-roll ticks from cues.json.
usage: python3 -I mixshow.py <render_dir> <reel.mp4> <T0> <END> <out.wav>"""
import json, subprocess, sys, wave
import numpy as np
R, REEL, T0, END, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
sr = 48000; rng = np.random.default_rng(3)
a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',REEL,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,dtype=np.float32).reshape(-1,2)
mix = np.zeros((int(END*sr)+sr,2),dtype=np.float32); o=int(T0*sr); n=min(len(a),len(mix)-o); mix[o:o+n] += a[:n]
def env(n,at,d): t=np.arange(n)/sr; return np.minimum(1,t/at)*np.exp(-t/d)
def roll():  # three soft key clicks + a light airy swish, like text scrolling up
    n=int(.32*sr); x=np.zeros(n)
    for k,d in enumerate([0,.07,.13]):
        m=int(.02*sr); c=np.convolve(rng.standard_normal(m),np.ones(6)/6,'same')*env(m,.0005,.004); s=int(d*sr); x[s:s+m]+=c*(1-.2*k)
    t=np.arange(n)/sr; w=np.convolve(rng.standard_normal(n),np.ones(40)/40,'same')*np.sin(np.pi*np.minimum(1,t/.3))*.5; return x+w
def whoosh():
    n=int(.6*sr); t=np.arange(n)/sr; return np.convolve(rng.standard_normal(n),np.ones(60)/60,'same')*np.sin(np.pi*t/.6)**2
lib={'roll':roll,'whoosh':whoosh}; lvl={'roll':-30,'whoosh':-32}
for t,k in json.load(open(f'{R}/cues.json')):
    s=lib[k](); s=s/np.max(np.abs(s))*10**(lvl[k]/20); i=int(t*sr); mix[i:i+len(s)] += s[:len(mix)-i,None]
mix=np.clip(mix,-1,1); pcm=(mix*32767).astype('<i2')
with wave.open(OUT,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())
