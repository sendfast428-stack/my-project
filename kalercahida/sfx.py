# All sounds are synthesised here; nothing sampled from the reference videos.
import numpy as np, wave, sys
R=48000;N=int(17*R);o=np.zeros((N,2));g=np.random.default_rng(4)
def add(t,x,v=1,pan=0):
    i=int(t*R);x=x[:N-i]*v;o[i:i+len(x),0]+=x*(1-max(0,pan));o[i:i+len(x),1]+=x*(1+min(0,pan))
def T(d):return np.arange(int(d*R))/R
def band(d,lo,hi):
    n=int(d*R);F=np.fft.rfft(g.normal(size=n));f=np.fft.rfftfreq(n,1/R);F*=np.exp(-((np.log(np.maximum(f,1))-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**2);x=np.fft.irfft(F,n);return x/abs(x).max()
def whoosh(d=.6):
    t=T(d)/d;a=band(d,250,900);b=band(d,1200,5000);e=np.sin(np.pi*t**.8)**2;return (a*(1-t)+b*t*.7)*e
def pop(f=520):t=T(.12);return np.sin(2*np.pi*(f*t+f*.035*(1-np.exp(-t*45))))*np.exp(-t*38)
def swipe():t=T(.3)/.3;return band(.3,2500,8000)*np.sin(np.pi*t)**2
def thud():t=T(.5);return np.sin(2*np.pi*(52*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*9)+.5*band(.5,300,2500)*np.exp(-t*55)
def crack():
    t=T(.7);x=np.zeros(len(t))
    for a in [0,.018,.05,.075,.13,.2]:
        i=int(a*R);b=band(.12,1500,9000)*np.exp(-T(.12)*60);x[i:i+len(b)]+=b*(1-a*3)
    return x+.6*np.sin(2*np.pi*48*t)*np.exp(-t*9)
def bell():
    t=T(1.8);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in[(784,.5,2.5),(988,.4,3),(1175,.35,3),(1568,.25,4),(2350,.1,6)])*np.minimum(1,t*90)
def riser(d):t=T(d)/d;return band(d,300,3500)*t**2.5+.3*np.sin(2*np.pi*np.cumsum(120+260*t)/R)*t**2
add(0,pop(430),.4);add(.3,pop(480),.35);add(.62,swipe(),.35);add(1.0,whoosh(.25),.3);add(1.18,thud(),.95)
add(1.95,pop(400),.4);add(2.35,crack(),.6);add(2.35,swipe(),.35);add(2.55,thud(),.5)
add(3.42,whoosh(.75),.5);add(4.05,pop(560),.45);add(4.45,band(.7,1800,5000)*np.sin(np.pi*T(.7)/.7)*.5,.3)
add(5.1,whoosh(.6),.45);add(5.4,pop(420),.35);add(5.75,swipe(),.4);add(6.0,thud(),.35)
add(7.3,whoosh(.6),.25)
for t in(7.75,8.0,8.3):add(t,pop(380),.22)
add(8.7,bell(),.3);add(8.95,riser(.95),.3);add(9.65,whoosh(.7),.55);add(10.05,thud(),.45);add(10.1,bell(),.5)
add(11.75,whoosh(.5),.6);add(11.98,pop(500),.35);add(12.58,pop(600),.4);add(12.85,swipe(),.4);add(13.15,pop(700),.3)
add(14.05,whoosh(.5),.6);add(14.25,pop(500),.35);add(15.0,swipe(),.4);add(15.3,pop(700),.3)
o*=.8/abs(o).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
