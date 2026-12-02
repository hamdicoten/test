# Synth bed (120 BPM, F major, bright) + Kokoro voiceover with ducking -> mix.wav
import numpy as np, wave, soundfile as sf
from numpy.fft import rfft,irfft
SR=48000; DUR=24.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(3)
mtof=lambda m:440*2**((m-69)/12)
def T(d): return np.arange(int(SR*d))/SR
def add(sig,t,g=1.0,pan=0.0):
    i=int(round(t*SR)); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*np.sqrt((1-pan)/2)*1.414; R[i:i+n]+=sig[:n]*g*np.sqrt((1+pan)/2)*1.414
def rhodes(m,dur,v=1):
    t=T(dur+1.0); f=mtof(m); mod=np.sin(2*np.pi*f*t)*1.1*np.exp(-t*3)
    s=np.sin(2*np.pi*f*t+mod)+.25*np.sin(4*np.pi*f*t)*np.exp(-t*2)
    rel=np.ones(len(t)); k=int(dur*SR); rel[k:]=np.exp(-np.arange(len(t)-k)/SR/.25)
    return s*np.minimum(t/.006,1)*np.exp(-t*.9)*rel*v
def kick(): t=T(.35); f=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8)
def bandnoise(d,fc,bw):
    n=int(SR*d); X=rfft(rng.standard_normal(n)); fr=np.fft.rfftfreq(n,1/SR); X*=np.exp(-((fr-fc)/bw)**2); x=irfft(X,n); return x/np.abs(x).max()
def clap(): t=T(.22); return bandnoise(.22,1500,900)*np.exp(-t*18)
def hat(): t=T(.05); x=np.diff(rng.standard_normal(len(t)),prepend=0); return x/np.abs(x).max()*np.exp(-t*80)
def bass(m,d): t=T(d); f=mtof(m); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.minimum(t/.005,1)*np.exp(-t*2.5)*np.minimum(1,(d-t)/.02)
def pluck(m,dec=7): t=T(.6); f=mtof(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(6*np.pi*f*t)*np.exp(-t*20))*np.minimum(t/.002,1)*np.exp(-t*dec)
def whoosh(d=.5): t=T(d); return bandnoise(d,2500,2000)*np.sin(np.pi*t/d)**2
def horn(t0):
    for k,m in enumerate([69,73]):
        t=T(.18); s=np.sign(np.sin(2*np.pi*mtof(m)*t))*.5+np.sin(2*np.pi*mtof(m)*t)*.5
        add(s*np.minimum(t/.01,1)*np.minimum(1,(.18-t)/.02),t0+k*.22,.05)
CH={'F':[53,57,60,64],'Dm':[50,53,57,60],'Bb':[46,50,53,57],'C':[48,52,55,62],'Gm':[43,50,53,58]}
RT={'F':41,'Dm':38,'Bb':34,'C':36,'Gm':43}
prog=['F','Dm','Bb','C']*3
for bar,c in enumerate(prog):
    t0=bar*2.0
    if t0>=DUR: break
    for k,m in enumerate(CH[c]): add(rhodes(m+12,1.8,.16),t0+k*.012,1,(k-1.5)*.25)
    add(rhodes(CH[c][2]+12,.4,.1),t0+1.5,1,.3)
    drums=bar>=1 and bar<11
    for b in range(4):
        tb=t0+b*.5
        if drums:
            if b in(0,2): add(kick(),tb,.5)
            if b in(1,3): add(clap(),tb,.16,.1)
            add(hat(),tb+.25,.07,-.3); add(hat(),tb,.04,.3)
        add(bass(RT[c]+(12 if b==3 else 0),.45),tb,.22)
# SFX
add(whoosh(),2.7,.06)                       # into map
for i,m in enumerate([77,81,84]): add(pluck(m),4.9+i*.08,.12,.2)   # pin drop
add(pluck(72,5),5.2,.12)                    # label
add(whoosh(),7.75,.06)                      # into station
add(whoosh(.6),11.5,.07)                    # zoom
for i in range(3): add(pluck([72,76,79][i]),13.15+i*.25,.13,(i-1)*.4)  # cards
add(whoosh(),15.25,.06); horn(17.2)          # jeep + horn
add(pluck(81,5),17.0,.1)                     # bubble
add(whoosh(),19.75,.06)
for i,m in enumerate([65,69,72,77]): add(pluck(m,4),20.1+i*.06,.12,(i-1.5)*.3)  # logo
# final ring
fade=np.ones(N); k=int(22.8*SR); fade[k:]=np.linspace(1,0,N-k)
# voiceover + ducking
VO=[(0,.35),(1,3.35),(2,8.45),(3,12.55),(4,15.75),(5,20.75)]
v=np.zeros(N)
for i,t0 in VO:
    s,sr=sf.read(f'vo{i}.wav'); 
    if sr!=SR: s=np.interp(np.arange(int(len(s)*SR/sr))*sr/SR,np.arange(len(s)),s)
    a=int(t0*SR); n=min(len(s),N-a); v[a:a+n]+=s[:n]
env=np.abs(v); w=int(.15*SR); env=np.convolve(env,np.ones(w)/w,'same'); duck=1-.45*np.clip(env/ (env.max()*.25),0,1)
L*=duck*fade; R*=duck*fade
v=v/np.abs(v).max()*.85
L+=v; R+=v
m=max(np.abs(L).max(),np.abs(R).max()); L/=m/0.9; R/=m/0.9
out=(np.stack([L,R],1)*32767).astype(np.int16)
with wave.open('mix.wav','wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(out.tobytes())
print('ok')
