import numpy as np, wave
sr=44100; D=15.0; n=int(sr*D); t=np.arange(n)/sr; out=np.zeros(n)
bpm=110; beat=60/bpm
def note(m): return 440*2**((m-69)/12)
def add(start,dur,f,amp,kind="saw",a=0.005,r=0.1,det=0):
    i0=int(start*sr); L=int((dur+r)*sr); i1=min(n,i0+L)
    if i0>=n: return
    tt=np.arange(i1-i0)/sr; w=np.zeros_like(tt)
    for d in ([0] if not det else [-det,0,det]):
        ph=(tt*f*(1+d))%1
        w+= (2*ph-1) if kind=="saw" else (np.sign(np.sin(2*np.pi*f*(1+d)*tt)) if kind=="sq" else np.sin(2*np.pi*f*(1+d)*tt))
    env=np.minimum(1,tt/a)*np.where(tt<dur,1,np.maximum(0,1-(tt-dur)/r))
    out[i0:i1]+=w*env*amp
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
bar=4*beat; pad=np.zeros(n)
k=0; s=0.0
while s<D:
    c=chords[k%4]
    for m in c: add(s,bar,note(m),0.035,"saw",a=0.3,r=0.4,det=0.004)
    for b in range(8): add(s+b*beat/2,beat/2*0.8,note(c[0]-24),0.13,"saw",r=0.03)
    arp=c+[c[0]+12]
    for i in range(16): add(s+i*beat/4,beat/4*0.6,note(arp[i%4]+12),0.05,"sq",r=0.05)
    s+=bar;k+=1
# simple lowpass
def lp(x,a): 
    y=np.empty_like(x);acc=0
    for i in range(len(x)): acc+=a*(x[i]-acc); y[i]=acc
    return y
out=lp(out,0.25)
# drums
for b in range(int(D/beat)+1):
    st=b*beat; i0=int(st*sr); L=int(0.25*sr); i1=min(n,i0+L)
    if i0>=n: break
    tt=np.arange(i1-i0)/sr
    out[i0:i1]+=0.5*np.sin(2*np.pi*(50+90*np.exp(-tt*30))*tt)*np.exp(-tt*12)
    if b%2==1: out[i0:i1]+=0.18*np.random.randn(i1-i0)*np.exp(-tt*18)
    for hh in (0,0.5):
        j0=int((st+hh*beat)*sr); j1=min(n,j0+int(0.05*sr))
        if j0<n: out[j0:j1]+=0.04*np.diff(np.random.randn(j1-j0+1))*np.exp(-np.arange(j1-j0)/sr*80)
# tape riser/glitch at cut 8.2
i=int(8.0*sr); j=int(8.4*sr); out[i:j]+=0.12*np.random.randn(j-i)*np.hanning(j-i)
# vintage wobble + fades
out*=np.minimum(1,t/0.6)*np.minimum(1,(D-t)/1.0)
out/=np.max(np.abs(out))*1.15
st=np.stack([out,np.roll(out,200)],1)
w=wave.open("music.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
