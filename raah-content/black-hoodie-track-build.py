import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=44100; L=14.0; N=int(sr*L); r=np.random.default_rng(3)
def flt(x,f,k,o=2): return sosfilt(butter(o,np.array(f)/(sr/2),k,output='sos'),x)
def put(b,t,x,g=1.0):
    i=int(t*sr); n=min(len(x),N-i)
    if n>0: b[i:i+n]+=x[:n]*g
T=lambda d:np.arange(int(sr*d))/sr
def kick():
    t=T(.32); f=46+130*np.exp(-t*38); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*10)+.25*flt(r.normal(size=len(t)),3000,'high')*np.exp(-t*220)
def bass(f,d,g=0):
    t=T(d); fr=f*(1+(g-1 if g else 0)*np.clip((t-d*.55)/(d*.3),0,1)); s=np.sin(2*np.pi*np.cumsum(fr)/sr); s=np.tanh(2.6*s)*.75+.12*np.sin(4*np.pi*np.cumsum(fr)/sr)
    return s*np.minimum(1,t*160)*np.exp(-t*1.1)*np.clip((d-t)/.05,0,1)
def clap():
    t=T(.28); n=flt(r.normal(size=len(t)),[900,7500],'band'); e=sum(np.where(t>=q,np.exp(-(t-q)*90),0) for q in (0,.011,.022))+.7*np.exp(-t*17); return n*e*.8
def hat(d=.05): t=T(max(d*4,.08)); return flt(r.normal(size=len(t)),7500,'high')*np.exp(-t/d)
def bell(f,d=1.1):
    t=T(d); return np.sin(2*np.pi*f*t+2.2*np.exp(-t*7)*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*4)*np.minimum(1,t*400)
mid=lambda m:440*2**((m-69)/12)
dr=np.zeros(N); ba=np.zeros(N); me=np.zeros(N); cl=np.zeros(N); pad=np.zeros(N)
KT=[2,3.5,5,6.5,7,7.5,8,9.5,10,10.5,11.75,12.5,13]      # same times as the picture cuts
BN=[29,29,25,25,27,28,29,29,27,25,25,28,29]
for i,t in enumerate(KT):
    put(dr,t,kick(),1.0); e=KT[i+1] if i+1<len(KT) else 14.0; put(ba,t,bass(mid(BN[i]),min(e-t,1.5),mid(BN[i+1])/mid(BN[i]) if i+1<len(KT) and e-t>1 else 0),.8)
for t in (3,5,7,9,11): put(cl,t,clap(),.9)
put(cl,12.75,clap(),.5)
t=2.0
while t<13:
    put(dr,t,hat(.028),.20 if round(t*4)%2 else .30); t+=.25
for t0 in (4.5,7.75,9.25,12.5):
    for k in range(6): put(dr,t0+k*.25/6*(1 if t0!=12.5 else 2),hat(.018),.10+.03*k)
for k in range(4): put(dr,1+k*.25,hat(.03),.34); put(cl,1+k*.25,clap(),.16+.05*k)       # four ticks for the quick cuts
for k in range(8): put(dr,1.5+k*.0625,hat(.015),.08+.03*k)
seq=[(0,77),(.5,80),(.75,84),(1.5,85),(2,84),(2.5,80),(3,79),(3.5,80)]
for bar in range(4):
    for o,m in seq:
        x=bar*4+o-(0 if bar else 0)
        if x<13: put(me,x,bell(mid(m-12 if bar%2 else m-12)),.30 if x>=2 else .22)
tt=T(L)
for a,b,ch in ((0,2,(53,56,60)),(2,5,(53,56,60)),(5,8,(49,53,56)),(8,10,(53,56,60)),(10,12.5,(49,53,56)),(12.5,14,(53,56,60))):
    m=((tt>=a)&(tt<b)); e=np.clip((tt-a)/.12,0,1)*np.clip((b-tt)/.12,0,1)*m
    for c in ch:
        for d in (-.12,.1): pad+=(2*((tt*mid(c+d))%1)-1)*e*.05
pad=flt(pad,900,'low')
ris=flt(r.normal(size=int(sr*2)),[500,6000],'band')*np.linspace(0,1,int(sr*2))**3*.35; put(pad,0,ris)
duck=np.ones(N)
for t in KT: i=int(t*sr); n=min(int(.28*sr),N-i); duck[i:i+n]=np.minimum(duck[i:i+n],.25+.75*np.linspace(0,1,n)**1.5)
gap=np.ones(N); gap[int(1.93*sr):int(2*sr)]=0       # breath before the drop
tl=T(1.6); IR=[flt(r.normal(size=len(tl)),[300,6500],'band')*np.exp(-tl*3.6) for _ in 'lr']
wet=me*1.0+cl*.35+pad*.3; out=[]
for ir in IR:
    rv=fftconvolve(wet,ir)[:N]; rv/=np.abs(rv).max()+1e-9
    out.append(((me*.8+pad)*duck+rv*.20*duck+dr*.85+cl*.55+ba*.62*np.where(duck<.5,.8,1))*gap)
x=np.stack(out,1); x[:,1]=np.roll(x[:,1],0); x=np.tanh(x*1.25); x*=.89/np.abs(x).max(); f=np.ones(N); f[int(13.2*sr):]=np.linspace(1,0,N-int(13.2*sr))**1.4; x*=f[:,None]
wavfile.write('raah_track.wav',sr,(x*32767).astype(np.int16))
m=x.mean(1); print('peak',np.abs(x).max().round(2),'rms/s',[round(float(np.sqrt((m[i*sr:(i+1)*sr]**2).mean())),2) for i in range(14)])
S=np.abs(np.fft.rfft(m))**2; F=np.fft.rfftfreq(N,1/sr); print({k:round(float(S[(F>=a)&(F<b)].sum()/S.sum()),3) for k,a,b in (('sub',20,90),('low',90,300),('mid',300,2500),('hi',2500,16000))})
