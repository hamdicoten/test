# CC0 music ("Happy Clappy" by John Bartmann) + Kokoro VO + light SFX, ducked -> mix.wav
import numpy as np, soundfile as sf, json, subprocess, wave
from numpy.fft import rfft,irfft
SR=48000; DUR=45.5; N=int(SR*DUR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','1.2','-t',str(DUR),'-i','music/happy_clappy.ogg','-ac','2','-ar',str(SR),'music/cut.wav'],check=True)
mus,_=sf.read('music/cut.wav'); mus=np.pad(mus,((0,max(0,N-len(mus))),(0,0)))[:N]
tt=np.arange(N)/SR
fade=np.clip(tt/0.4,0,1)*np.clip((DUR-tt)/2.5,0,1)
L=mus[:,0]*fade; R=mus[:,1]*fade
rng=np.random.default_rng(2)
def T(d): return np.arange(int(SR*d))/SR
def bandnoise(d,fc,bw):
    n=int(SR*d); X=rfft(rng.standard_normal(n)); fr=np.fft.rfftfreq(n,1/SR); X*=np.exp(-((fr-fc)/bw)**2); x=irfft(X,n); return x/np.abs(x).max()
fx=np.zeros(N)
def add(sig,t,g):
    i=int(t*SR); n=min(len(sig),N-i); fx[i:i+n]+=sig[:n]*g
def tick(f=2500): t=T(.04); return bandnoise(.04,f,1200)*np.exp(-t*120)
def pluck(f,dec=7): t=T(.5); return np.sin(2*np.pi*f*t)*np.exp(-t*dec)*np.minimum(t/.002,1)
# beans landing (scene 2)
for i in range(14): add(tick(1800+i*60),4.0+.4+i*.22+.7,.25)
add(pluck(880),4+2.8,.25)
# grinder buzz 11-15
t=T(4.0); buzz=(np.sign(np.sin(2*np.pi*90*t))*.4+bandnoise(4.0,1200,700)*.6)*np.minimum(t/.1,1)*np.minimum((4-t)/.2,1); add(buzz,11.0,.07)
add(bandnoise(.12,600,300)*np.exp(-T(.12)*30),13.0,.35)   # FRESH stamp thump
# tamp thunk
add(np.sin(2*np.pi*70*T(.3))*np.exp(-T(.3)*18),16+2.15,.35); add(pluck(1320,9),16+2.5,.2)
# espresso: drip ticks + hiss
for k in range(40): add(tick(3000+rng.uniform(-400,400)),22.8+k*.11,.1)
t=T(4.5); add(bandnoise(4.5,4500,2500)*np.minimum(t/.3,1)*np.minimum((4.5-t)/.4,1),22.9,.03)
for i,f in enumerate([1047,1319,1568]): add(pluck(f),25.6+i*.08,.18)
# steam wand hiss 28.5-32.5
t=T(4.0); add(bandnoise(4.0,6000,3000)*np.minimum(t/.2,1)*np.minimum((4-t)/.4,1)*(1+.3*np.sin(2*np.pi*3*t)),28.5,.06)
# heart sparkle + outro
for i,f in enumerate([784,988,1175,1568]): add(pluck(f,5),36.4+i*.07,.2)
for i,f in enumerate([523,659,784,1047]): add(pluck(f,4),39.6+i*.06,.2)
L+=fx; R+=fx
# voiceover
W=json.load(open('words.json')); starts=W['starts']
vv=np.zeros(N)
for i,t0 in enumerate(starts):
    s,sr=sf.read(f'vo{i}.wav')
    if sr!=SR: s=np.interp(np.arange(int(len(s)*SR/sr))*sr/SR,np.arange(len(s)),s)
    a=int(t0*SR); n=min(len(s),N-a); vv[a:a+n]+=s[:n]
env=np.abs(vv); w=int(.2*SR); env=np.convolve(env,np.ones(w)/w,'same'); duck=1-.62*np.clip(env/(env.max()*.2),0,1)
L*=duck; R*=duck
mpk=max(np.abs(L).max(),np.abs(R).max()); L*=0.42/mpk; R*=0.42/mpk
vv=vv/np.abs(vv).max()*.85; L+=vv; R+=vv
pk=max(np.abs(L).max(),np.abs(R).max()); L/=pk/.93; R/=pk/.93
out=(np.stack([L,R],1)*32767).astype(np.int16)
with wave.open('mix.wav','wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(out.tobytes())
print('ok')
