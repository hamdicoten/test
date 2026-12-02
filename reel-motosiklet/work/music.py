# Motor + wind + SFX + light 120 BPM groove + Kokoro voiceover (ducked) -> mix.wav
import numpy as np, wave, soundfile as sf
from numpy.fft import rfft,irfft
SR=48000; DUR=25.0; N=int(SR*DUR); tt=np.arange(N)/SR
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(4)
mtof=lambda m:440*2**((m-69)/12)
def T(d): return np.arange(int(SR*d))/SR
def add(sig,t,g=1.0,pan=0.0):
    i=int(round(t*SR)); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*np.sqrt((1-pan)/2)*1.414; R[i:i+n]+=sig[:n]*g*np.sqrt((1+pan)/2)*1.414
def smooth(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def bandnoise(d,fc,bw):
    n=int(SR*d); X=rfft(rng.standard_normal(n)); fr=np.fft.rfftfreq(n,1/SR); X*=np.exp(-((fr-fc)/bw)**2); x=irfft(X,n); return x/np.abs(x).max()
# ---- speed curve (same as video) ----
v=np.where(tt<13,14*smooth(tt/1.6),np.where(tt<16.2,14+(3.5-14)*smooth((tt-13)/3.2),3.5))
arr=(tt>=17.0)
bx=np.clip((tt-17.0)/1.9,0,1); vb=np.where(arr,3*(1-bx)**2*3.5+np.where(tt<18.9,1.2,0),0)
spd=np.where(tt<17.0,v,vb)
ride_gain=np.where(tt<17.0,1,np.clip(1-(tt-17.0)/.15,0,1)*0+np.where(tt<19.6,.55,np.clip(.55-(tt-19.6)*1.2,0,1)))
# ---- engine: pulsed saw-ish with gear shifts ----
gear=np.minimum(3,1+(spd>6)+(spd>10)); rpm=1200+spd/ np.array([1,4.5,8,11.5])[gear.astype(int)]*4.5*900
rpm=np.where(tt<.3,1100,rpm)
f=rpm/60*1.0
ph=2*np.pi*np.cumsum(f)/SR
eng=(np.sin(ph)+.6*np.sin(2*ph)+.35*np.sin(3*ph+.5)+.2*np.sin(5*ph))*(0.65+.35*np.sign(np.sin(ph/2)))
X=rfft(eng); fr=np.fft.rfftfreq(N,1/SR); X*=1/(1+(fr/900)**2); eng=irfft(X,N); eng/=np.abs(eng).max()
eng*=(0.55+0.45*spd/14)*ride_gain
L+=eng*.20; R+=eng*.20
# wind
wind=bandnoise(DUR,700,900); wind*=np.clip(spd/14,0,1)**1.5*np.where(tt<17,1,0)
L+=wind*.07; R+=wind*.065
# ---- light groove ----
def rhodes(m,dur,vv=1):
    t=T(dur+1.0); fq=mtof(m); mod=np.sin(2*np.pi*fq*t)*1.1*np.exp(-t*3)
    s=np.sin(2*np.pi*fq*t+mod)+.25*np.sin(4*np.pi*fq*t)*np.exp(-t*2)
    rel=np.ones(len(t)); k=int(dur*SR); rel[k:]=np.exp(-np.arange(len(t)-k)/SR/.25)
    return s*np.minimum(t/.006,1)*np.exp(-t*.9)*rel*vv
def kick(): t=T(.35); fq=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(fq)/SR)*np.exp(-t*8)
def clap(): t=T(.22); return bandnoise(.22,1500,900)*np.exp(-t*18)
def hat(): t=T(.05); x=np.diff(rng.standard_normal(len(t)),prepend=0); return x/np.abs(x).max()*np.exp(-t*80)
def bass(m,d): t=T(d); fq=mtof(m); return (np.sin(2*np.pi*fq*t)+.3*np.sin(4*np.pi*fq*t))*np.minimum(t/.005,1)*np.exp(-t*2.5)*np.minimum(1,(d-t)/.02)
def pluck(m,dec=7): t=T(.6); fq=mtof(m); return (np.sin(2*np.pi*fq*t)+.35*np.sin(6*np.pi*fq*t)*np.exp(-t*20))*np.minimum(t/.002,1)*np.exp(-t*dec)
def whoosh(d=.5): t=T(d); return bandnoise(d,2500,2000)*np.sin(np.pi*t/d)**2
CH={'F':[53,57,60,64],'Dm':[50,53,57,60],'Bb':[46,50,53,57],'C':[48,52,55,62]}; RT={'F':41,'Dm':38,'Bb':34,'C':36}
for bar,c in enumerate(['F','C','Dm','Bb']*4):
    t0=bar*2.0
    if t0>=24: break
    for k,m in enumerate(CH[c]): add(rhodes(m+12,1.8,.13),t0+k*.012,1,(k-1.5)*.25)
    drums=1<=bar<11
    for b in range(4):
        tb=t0+b*.5
        if drums:
            if b in(0,2): add(kick(),tb,.38)
            if b in(1,3): add(clap(),tb,.12,.1)
            add(hat(),tb+.25,.05,-.3)
        add(bass(RT[c]+(12 if b==3 else 0),.45),tb,.17)
# ---- SFX ----
def horn(t0,m1=67,m2=71,g=.045):
    for k,m in enumerate([m1,m2]):
        t=T(.16); s=np.sign(np.sin(2*np.pi*mtof(m)*t))*.5+np.sin(2*np.pi*mtof(m)*t)*.5
        add(s*np.minimum(t/.01,1)*np.minimum(1,(.16-t)/.02),t0+k*.2,g,-.4)
horn(6.1)     # jeepney passing beep
def tick(): t=T(.03); return bandnoise(.03,3200,1500)*np.exp(-t*200)
t0=13.6
while t0<17:
    add(tick(),t0,.12,.5); add(tick(),t0+.19,.08,.5); t0+=1/1.3
add(whoosh(.7),16.6,.12); 
for i,m in enumerate([72,76,79,84]): add(pluck(m),18.7+i*.07,.11,(i-1.5)*.3)
for i in range(3): add(pluck([72,76,79][i]),20.25+i*.2,.12,(i-1)*.4)
add(whoosh(),21.3,.06)
for i,m in enumerate([65,69,72,77]): add(pluck(m,4),21.6+i*.06,.12,(i-1.5)*.3)
fade=np.ones(N); k=int(23.8*SR); fade[k:]=np.linspace(1,0,N-k)
# ---- voiceover + duck ----
VO=[(0,.4),(1,3.5),(2,9.3),(3,13.2),(4,17.7),(5,22.1)]
vv=np.zeros(N)
for i,t0 in VO:
    s,sr=sf.read(f'vo{i}.wav')
    if sr!=SR: s=np.interp(np.arange(int(len(s)*SR/sr))*sr/SR,np.arange(len(s)),s)
    a=int(t0*SR); n=min(len(s),N-a); vv[a:a+n]+=s[:n]
env=np.abs(vv); w=int(.15*SR); env=np.convolve(env,np.ones(w)/w,'same'); duck=1-.5*np.clip(env/(env.max()*.25),0,1)
L*=duck*fade; R*=duck*fade
vv=vv/np.abs(vv).max()*.85; L+=vv; R+=vv
m=max(np.abs(L).max(),np.abs(R).max()); L/=m/0.9; R/=m/0.9
out=(np.stack([L,R],1)*32767).astype(np.int16)
with wave.open('mix.wav','wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(out.tobytes())
print('ok')
