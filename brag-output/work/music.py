import numpy as np, wave
SR=48000; DUR=20.0; N=int(SR*DUR); BPM=120; B=60/BPM
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(3)
def mtof(m): return 440*2**((m-69)/12)
def add(sig,t,gain=1.0,pan=0.0):
    i=int(round(t*SR)); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*gain*np.sqrt((1-pan)/2)*1.414; R[i:i+n]+=sig[:n]*gain*np.sqrt((1+pan)/2)*1.414
def env(n,a,d):
    t=np.arange(n)/SR; e=np.minimum(t/a,1)*np.exp(-t/d); return e
def rhodes(m,dur,vel=1):
    n=int(SR*(dur+1.2)); t=np.arange(n)/SR; f=mtof(m)
    mod=np.sin(2*np.pi*f*t)*1.2*np.exp(-t*3)
    s=np.sin(2*np.pi*f*t+mod)+0.25*np.sin(2*np.pi*2*f*t)*np.exp(-t*2)
    e=env(n,0.006,0.9)
    rel=np.ones(n); k=int(dur*SR); rel[k:]=np.exp(-np.arange(n-k)/SR/0.25)
    return s*e*rel*vel*(1+0.1*np.sin(2*np.pi*5*t))
def kick():
    n=int(SR*0.4); t=np.arange(n)/SR; f=48+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
def clap():
    n=int(SR*0.25); t=np.arange(n)/SR; x=rng.standard_normal(n)
    from numpy.fft import rfft,irfft
    X=rfft(x); fr=np.fft.rfftfreq(n,1/SR); X*=np.exp(-((fr-1500)/900)**2); x=irfft(X,n)
    e=np.exp(-t*18)*(1+0.6*np.exp(-((t-0.012)/0.003)**2)); return x/np.abs(x).max()*e
def hat():
    n=int(SR*0.05); t=np.arange(n)/SR; x=rng.standard_normal(n); x=np.diff(x,prepend=0); return x/np.abs(x).max()*np.exp(-t*80)
def bass(m,dur):
    n=int(SR*dur); t=np.arange(n)/SR; f=mtof(m)
    s=np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t); return s*np.minimum(t/0.005,1)*np.exp(-t*2.5)*np.minimum(1,(dur-t)/0.02)
def pluck(m):
    n=int(SR*0.6); t=np.arange(n)/SR; f=mtof(m)
    s=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*3*f*t)*np.exp(-t*20); return s*np.minimum(t/0.002,1)*np.exp(-t*7)
# chords (F major)
chords={'F':[53,57,60,64],'Dm':[50,53,57,60],'Bb':[46,50,53,57],'C':[48,52,55,62]}
roots={'F':41,'Dm':38,'Bb':34,'C':36}
prog=['F','Dm','Bb','C','F','Dm','Bb','C','F','F']
for bar,c in enumerate(prog):
    t0=bar*2*B*2  # 2s per bar (4 beats * 0.5)
    t0=bar*4*B
    if bar<8:
        # rhodes: hit on 1, syncopated stab on the 'and' of 2
        for i,m in enumerate(chords[c]): add(rhodes(m,1.1,0.18),t0+i*0.008,pan=-0.3+0.2*i)
        for i,m in enumerate(chords[c]): add(rhodes(m+12 if i==3 else m,0.4,0.11),t0+1.5*B*2/2*2/2+0.75,pan=0.2)
        # bass
        r=roots[c]
        for bt,mm,d in [(0,r,0.45),(1.5,r,0.2),(2,r+12,0.2),(3,r+7,0.4)]: add(bass(mm,d),t0+bt*B,0.32)
    # drums
    if bar<9:
        for b in range(4):
            tb=t0+b*B
            if b in (0,2) or (b==3 and bar%2==1): add(kick(),tb if b!=3 else tb+B/2,0.55)
            if b in (1,3): add(clap(),tb,0.16,pan=0.1)
            for h in range(4):
                add(hat(),tb+h*B/4,0.05 if h%2 else 0.08,pan=0.35)
# final chord at 17 (on beat) ringing out
for i,m in enumerate([53,57,60,64,69]): add(rhodes(m,2.3,0.17),17.0+i*0.012,pan=-0.3+0.15*i)
add(bass(41,2.5),17.0,0.32); add(kick(),17.0,0.6)
# sparkle arpeggio over the grid (16ths), in F
for i,m in enumerate([72,76,79,81,84,88]): add(pluck(m),17.5+i*0.125,0.07,pan=-0.5+0.2*i)
# SFX: fan deal plucks (16ths) 3.5..
for i,m in enumerate([65,69,72,74,77,81]): add(pluck(m),3.5+i*0.125,0.06,pan=-0.5+0.2*i)
# dish landings: soft pluck on beat 1 of each bar 5..15 (+ pentatonic walk)
for k,m in enumerate([72,74,77,79,81,84]): add(pluck(m),5.0+2*k+0.5,0.07,pan=0.15)
add(pluck(77),0.5,0.07)
# whoosh: filtered noise swells before reveal cut and grid cut
def swell(d):
    n=int(SR*d); t=np.arange(n)/SR; x=rng.standard_normal(n)
    x=np.convolve(x,np.ones(30)/30,'same'); return x*(t/d)**2.5
add(swell(1.0),16.0,0.18); add(swell(0.5),2.5,0.12)
# reverb
ir_n=int(SR*1.6); irt=np.arange(ir_n)/SR
irL=rng.standard_normal(ir_n)*np.exp(-irt*3.2); irR=rng.standard_normal(ir_n)*np.exp(-irt*3.2)
from numpy.fft import rfft,irfft
def conv(x,h): m=len(x)+len(h); return irfft(rfft(x,m)*rfft(h,m),m)[:len(x)]
wL=conv(L,irL); wR=conv(R,irR); sc=np.abs(np.concatenate([wL,wR])).max()/np.abs(np.concatenate([L,R])).max()
L=L+0.18*wL/sc; R=R+0.18*wR/sc
fade=np.ones(N); k=int(19.2*SR); fade[k:]=np.linspace(1,0,N-k)**1.5
L*=fade; R*=fade
x=np.stack([L,R],1); x=np.tanh(x/np.abs(x).max()*1.2)/np.tanh(1.2)*0.89
with wave.open('music.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
print('ok')
