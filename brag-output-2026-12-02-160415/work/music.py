import numpy as np, wave
from numpy.fft import rfft,irfft
SR=48000; DUR=24.0; N=int(SR*DUR); B=0.5
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(5)
mtof=lambda m:440*2**((m-69)/12)
def add(sig,t,g=1.0,pan=0.0):
    i=int(round(t*SR)); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*np.sqrt((1-pan)/2)*1.414; R[i:i+n]+=sig[:n]*g*np.sqrt((1+pan)/2)*1.414
def T(d): return np.arange(int(SR*d))/SR
def rhodes(m,dur,v=1):
    t=T(dur+1.2); f=mtof(m); mod=np.sin(2*np.pi*f*t)*1.1*np.exp(-t*3)
    s=np.sin(2*np.pi*f*t+mod)+.25*np.sin(4*np.pi*f*t)*np.exp(-t*2)
    rel=np.ones(len(t)); k=int(dur*SR); rel[k:]=np.exp(-np.arange(len(t)-k)/SR/.3)
    return s*np.minimum(t/.006,1)*np.exp(-t*.9)*rel*v
def kick():
    t=T(.4); f=48+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
def bandnoise(d,fc,bw):
    n=int(SR*d); x=rng.standard_normal(n); X=rfft(x); fr=np.fft.rfftfreq(n,1/SR); X*=np.exp(-((fr-fc)/bw)**2); x=irfft(X,n); return x/np.abs(x).max()
def clap(): t=T(.25); return bandnoise(.25,1500,900)*np.exp(-t*18)
def hat(): t=T(.05); x=np.diff(rng.standard_normal(len(t)),prepend=0); return x/np.abs(x).max()*np.exp(-t*80)
def bass(m,d): t=T(d); f=mtof(m); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.minimum(t/.005,1)*np.exp(-t*2.5)*np.minimum(1,(d-t)/.02)
def pluck(m,dec=7): t=T(.6); f=mtof(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(6*np.pi*f*t)*np.exp(-t*20))*np.minimum(t/.002,1)*np.exp(-t*dec)
def chomp(): t=T(.09); return bandnoise(.09,900,500)*np.exp(-t*60)
def step(): t=T(.06); return bandnoise(.06,2500,1200)*np.exp(-t*90)
def meow(t0,f0,f1,f2,d):
    t=T(d); u=t/d; f=np.where(u<.4,f0+(f1-f0)*(u/.4),f1+(f2-f1)*((u-.4)/.6))
    ph=2*np.pi*np.cumsum(f)/SR; s=sum(a*np.sin(k*ph) for k,a in [(1,1),(2,.55),(3,.35),(4,.2),(5,.1)])
    e=np.sin(np.pi*u)**.6*(1+.15*np.sin(2*np.pi*7*t)); add(s*e,t0,.09,.1)
def trombone(m,t0,d):
    t=T(d); f=mtof(m)*(1+.012*np.sin(2*np.pi*5.5*t)*np.minimum(t/.2,1))*(1-.03*(t/d)**2)
    ph=2*np.pi*np.cumsum(f)/SR; s=sum(a*np.sin(k*ph) for k,a in [(1,1),(2,.6),(3,.45),(4,.25),(5,.15)])
    add(s*np.minimum(t/.04,1)*np.minimum(1,(d-t)/.08),t0,.11)
CH={'F':[53,57,60,64],'Dm':[50,53,57,60],'Bb':[46,50,53,57],'C':[48,52,55,62]}
RT={'F':41,'Dm':38,'Bb':34,'C':36}
prog=['Dm','Bb','F','Dm','Bb','C','F','Dm','Bb','C','Bb','F']  # 12 bars
for bar,c in enumerate(prog):
    t0=bar*2.0
    if bar<9:
        sad=bar<2
        for i,m in enumerate(CH[c]): add(rhodes(m,1.6 if sad else 1.1,.15 if sad else .17),t0+i*.01,pan=-.3+.2*i)
        if not sad:
            for i,m in enumerate(CH[c]): add(rhodes(m+12 if i==3 else m,.4,.1),t0+1.5,pan=.2)
            for bt,mm,d in [(0,RT[c],.45),(1.5,RT[c],.2),(2,RT[c]+12,.2),(3,RT[c]+7,.4)]: add(bass(mm,d),t0+bt*B,.3)
        else:
            for k,m in enumerate([69,65,62,60]): add(pluck(m,5),t0+k*.5+.0,.035,-.2)
    full=bar>=6 and bar<9
    if 2<=bar<9:
        for b in range(4):
            tb=t0+b*B
            if b in(0,2) or (b==3 and full): add(kick(),tb if b!=3 else tb+.25,.5)
            if b in(1,3) and (bar>=3): add(clap(),tb,.14,.1)
            for h in range(4 if full else 2):
                add(hat(),tb+h*B/(4 if full else 2),.05 if h%2 else .075,.35)
# tummy rumbles
for t0 in [1.5,3.0]:
    t=T(.9); add(np.sin(2*np.pi*(55+10*np.sin(2*np.pi*6*t))*t)*np.sin(np.pi*t/.9)*(.6+.4*np.sin(2*np.pi*11*t)),t0,.22)
add(pluck(81),4.5,.08)        # "!"
add(pluck(77),4.75,.05)
for c in [6.0,6.25,6.5,6.75,7.0,7.25,7.5,8.5,8.75,9.0,9.25,9.5,9.75]: add(chomp(),c,.12,(rng.random()-.5)*.3)
for i,m in enumerate([72,76,79,84,88,84,79,76]): add(pluck(m),9.0+i*.25,.045,-.4+.1*i)  # hearts
meow(10.25,520,820,560,.55); meow(11.0,560,900,480,.7)
# arrivals
LAND=[13.0,13.75,14.5,15.0,15.5,15.75,16.0,16.25,16.5,16.75,16.875,17.0,17.125,17.25]
sc=[65,67,69,72,74,77,79,81,84,86,89,91,93,96]
for k,Lt in enumerate(LAND):
    d=max(.45,.8-k*.03)
    for j in range(4): add(step(),Lt-d+j*d/4,.05,.4)
    add(pluck(sc[k]),Lt,.05,(k%3-1)*.3)
# sad trombone 18.5
for i,(m,d) in enumerate([(62,.45),(61,.45),(60,.45),(59,1.2)]): trombone(m,18.5+i*.5,d)
# final warm chords
for i,m in enumerate([46,50,53,57,62]): add(rhodes(m,1.8,.14),20.5+i*.012,pan=-.3+.15*i)
for i,m in enumerate([41,53,57,60,64,69]): add(rhodes(m,2.4,.14),22.0+i*.012,pan=-.3+.12*i)
add(bass(34,1.8),20.5,.25); add(bass(29,1.9),22.0,.25)
for i,m in enumerate([72,76,79,81]): add(pluck(m),20.0+i*.25,.04,.3)
ir=int(SR*1.6); it=np.arange(ir)/SR
def conv(x,h): m=len(x)+len(h); return irfft(rfft(x,m)*rfft(h,m),m)[:len(x)]
wL=conv(L,rng.standard_normal(ir)*np.exp(-it*3.2)); wR=conv(R,rng.standard_normal(ir)*np.exp(-it*3.2))
sc_=np.abs(np.concatenate([wL,wR])).max()/np.abs(np.concatenate([L,R])).max(); L=L+.18*wL/sc_; R=R+.18*wR/sc_
f=np.ones(N); k=int(23.0*SR); f[k:]=np.linspace(1,0,N-k)**1.5; L*=f; R*=f
x=np.stack([L,R],1); x=np.tanh(x/np.abs(x).max()*1.2)/np.tanh(1.2)*.89
with wave.open('music.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
