# All sounds are synthesised here; nothing sampled from the reference videos.
import numpy as np, wave, sys
R=48000;N=int(61.2*R);o=np.zeros((N,2));g=np.random.default_rng(4)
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
B=int
def whip(c):add(c-.28,whoosh(.55),.55)
def leak(c):add(c-.35,whoosh(.75),.4)
add(0,pop(430),.35);add(.94,pop(480),.3);add(1.28,swipe(),.35);add(1.42,whoosh(.22),.3);add(1.68,thud(),.95)
add(3.72,pop(400),.35);add(4.07,swipe(),.3);add(4.1,crack(),.65);add(4.45,thud(),.55)
leak(5.62);add(5.75,whoosh(.45),.25);add(6.44,swipe(),.35);add(7.1,thud(),.6);whip(7.62);add(8.95,riser(.55)[::-1],.3);add(9.5,swipe(),.35);add(9.8,thud(),.35)
leak(10.06);add(10.27,pop(520),.35);add(11.04,swipe(),.4);add(12.25,whoosh(.5),.4);add(12.8,swipe(),.35)
add(13.5,whoosh(.7),.22);add(14.35,swipe(),.3);add(15.84,swipe(),.35);add(16.2,thud(),.4)
add(18.87,pop(380),.2);add(19.92,pop(400),.2);add(20.42,bell(),.28);add(20.5,riser(.95),.32);add(21.38,whoosh(.7),.55);add(21.75,thud(),.45);add(22.2,bell(),.4);add(22.74,swipe(),.35)
for c in(23.7,26.07,28.66,30.96,33.62,35.98,44.82,52.26):whip(c)
add(24.3,pop(600),.35);add(26.8,pop(620),.35)
for t in(24.84,27.26,27.84,29.66,32.83,34.73,36.5,37.78,38.98):add(t,swipe(),.32);add(t+.33,pop(700),.22)
add(37.65,whoosh(.4),.25);add(38.45,whoosh(.4),.25)
leak(40.02);add(40.17,swipe(),.3);add(41.6,swipe(),.2);add(42.4,thud(),.55);add(42.42,pop(500),.35);add(42.86,swipe(),.35)
add(45.24,swipe(),.3);add(46.96,swipe(),.35);add(47.3,pop(700),.25);add(47.55,whoosh(.5),.45);add(48.4,thud(),.6);add(48.42,bell(),.25);add(48.81,swipe(),.35)
leak(49.62);add(49.75,pop(480),.25);add(49.9,pop(560),.25);add(51.5,swipe(),.35);add(51.75,bell(),.4)
add(53.05,pop(900),.5);add(53.09,bell(),.2);add(54.3,whoosh(.4),.25);add(57.23,swipe(),.35);add(57.6,thud(),.5)
add(58.5,whoosh(.7),.5);add(58.95,bell(),.5);add(59.2,pop(600),.3)
if len(sys.argv)>2:  # soft original music bed: tense drone, then warm plucks after the brand reveal
    sx=o.copy();o[:]=0
    def n(m):return 440*2**((m-69)/12)
    def pad(m,d,v):
        t=T(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return v*e*sum(np.sin(2*np.pi*n(m)*k*t*(1+q)+q*900)/k**2 for k in(1,2,3)for q in(-.0015,.0015))
    def pl(m,v):t=T(1.4);return v*np.exp(-t*4.5)*(np.sin(2*np.pi*n(m)*t)+.35*np.sin(4*np.pi*n(m)*t)*np.exp(-t*5))*np.minimum(1,t*200)
    for a,ch in[(0,(38,45,53)),(5.4,(34,46,53)),(10.8,(36,43,51)),(16.2,(38,45,57))]:
        for m in ch:add(a,pad(m,6.2,.25))
    for i in range(38):add(.6*i if .6*i<16.8 else 90,pl(86,.05)) if .6*i<16.8 else None
    CH=[(48,(60,64,67,72)),(43,(59,62,67,71)),(45,(60,64,69,72)),(41,(60,65,69,72))];q=.3;t0=21.6;i=0
    while t0+i*q<59.3:
        b,c=CH[(i//8)%4]
        if i%8==0:
            add(t0+i*q,pl(b,.5))
            for m in c[:3]:add(t0+i*q,pad(m,2.9,.07))
        if i%8==4:add(t0+i*q,pl(b+7,.3))
        m=c[(0,2,1,3,2,1,3,2)[i%8]];add(t0+i*q,pl(m+12,.16),pan=.3*(-1)**i)
        if i%4==2:h=band(.05,6000,12000)*np.exp(-T(.05)*80);add(t0+i*q,h,.06)
        i+=1
    add(59.4,pl(48,.5))
    for m in(60,64,67,72):add(59.4,pl(m+12,.2))
    fade=np.clip((N/R-np.arange(N)/R)/1.5,0,1)[:,None];o*=fade
o*=.8/abs(o).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
