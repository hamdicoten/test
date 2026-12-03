import numpy as np, wave
sr=44100; D=55.0; n=int(sr*D); t=np.arange(n)/sr; out=np.zeros(n); rng=np.random.default_rng(1)
bpm=88; beat=60/bpm
f=lambda m:440*2**((m-69)/12)
def add(st,dur,fr,amp,kind="sine",a=0.01,r=0.2,buf=None):
    buf=out if buf is None else buf
    i0=int(st*sr); i1=min(n,i0+int((dur+r)*sr))
    if i0>=n: return
    tt=np.arange(i1-i0)/sr
    if kind=="keys": w=np.sin(2*np.pi*fr*tt)+.35*np.sin(4*np.pi*fr*tt)+.1*np.sin(6*np.pi*fr*tt)
    elif kind=="tri": w=2*np.abs(2*((tt*fr)%1)-1)-1
    else: w=np.sin(2*np.pi*fr*tt)
    env=np.minimum(1,tt/a)*np.where(tt<dur,np.exp(-tt*1.2),np.exp(-dur*1.2)*np.maximum(0,1-(tt-dur)/r))
    buf[i0:i1]+=w*env*amp
ch=[[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]] # Fmaj7 Em7 Dm7 Cmaj7
bar=4*beat; s=0; k=0
while s<D:
    c=ch[k%4]
    for i,m in enumerate(c): add(s+i*0.03,bar*0.9,f(m),0.07,"keys",a=0.02,r=0.5)
    add(s,bar*.45,f(c[0]-24),0.22,"tri",r=.1); add(s+bar*.5,bar*.4,f(c[0]-24),0.18,"tri",r=.1)
    mel=[c[3]+12,c[2]+12,c[1]+12,c[2]+12]
    for i in range(4):
        if rng.random()<.7: add(s+i*beat+beat*.5,beat*.4,f(mel[i]),0.05,"sine",r=.3)
    s+=bar;k+=1
for b in range(int(D/beat)+1):
    st=b*beat; i0=int(st*sr); i1=min(n,i0+int(.3*sr))
    if i0>=n: break
    tt=np.arange(i1-i0)/sr
    if b%4 in (0,) or b%8==6: out[i0:i1]+=.45*np.sin(2*np.pi*(45+70*np.exp(-tt*25))*tt)*np.exp(-tt*9)
    if b%2==1: out[i0:i1]+=.12*rng.standard_normal(i1-i0)*np.exp(-tt*22)
    for h in (0,.5):
        j0=int((st+h*beat)*sr); j1=min(n,j0+int(.04*sr))
        if j0<n: out[j0:j1]+=.025*np.diff(rng.standard_normal(j1-j0+1))*np.exp(-np.arange(j1-j0)/sr*90)
# smooth (cheap lowpass)
k=np.ones(6)/6; out=np.convolve(out,k,mode='same')
# vinyl crackle
cr=np.zeros(n); idx=rng.integers(0,n,int(D*14)); cr[idx]=rng.uniform(-.25,.25,len(idx)); out+=np.convolve(cr,np.exp(-np.arange(40)/6),mode='same')*.3
out*=0.8
# SFX: engine 0-6.4s
i1=int(6.4*sr); tt=t[:i1]; fr=55+25*(1-np.clip(tt/6.2,0,1))**1.5
ph=np.cumsum(fr)/sr; eng=(2*(ph%1)-1)*.10*np.minimum(1,tt/.3)*np.clip((6.4-tt)/.5,0,1)
out[:i1]+=np.convolve(eng,np.ones(20)/20,mode='same')
# pump beeps 6.5
for st in (6.5,6.65): add(st,.08,1800,.12,"sine",a=.002,r=.02)
# door bell 13.0
for i,m in enumerate([88,84]): add(13.0+i*.18,.6,f(m),.18,"sine",a=.002,r=.6)
# phone ring 32.2
for st in (32.15,32.45,32.95,33.25):
    i0=int(st*sr); i1=i0+int(.22*sr); tt=np.arange(i1-i0)/sr
    out[i0:i1]+=.09*np.sign(np.sin(2*np.pi*20*tt))*np.sin(2*np.pi*1400*tt)
# clock ticks during 22:00 fast-forward
for x in np.arange(38.4,44.4,.25): add(x,.02,3000,.06,"sine",a=.001,r=.01)
out*=np.minimum(1,t/.8)*np.minimum(1,(D-t)/1.5)
out/=np.max(np.abs(out))*1.12
st=np.stack([out,np.roll(out,180)],1)
w=wave.open("music.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
print("audio ok")
