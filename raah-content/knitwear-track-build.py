import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=44100; b=.55; L=24*b; N=int(sr*L); r=np.random.default_rng(5)
fl=lambda x,f,k,o=2:sosfilt(butter(o,np.array(f)/(sr/2),k,output='sos'),x); T=lambda d:np.arange(int(sr*d))/sr; mid=lambda m:440*2**((m-69)/12)
def put(B,t,x,g=1):
    i=int(t*sr); n=min(len(x),N-i)
    if n>0 and i>=0: B[i:i+n]+=x[:n]*g
def kick(): t=T(.28); return np.sin(2*np.pi*np.cumsum(48+85*np.exp(-t*32))/sr)*np.exp(-t*12)
def rim(): t=T(.09); return (np.sin(2*np.pi*1750*t)*.5+np.sin(2*np.pi*820*t)*.5)*np.exp(-t*70)+fl(r.normal(size=len(t)),[1500,8000],'band')*np.exp(-t*110)*.5
def shk(d=.03): t=T(.1); return fl(r.normal(size=len(t)),6500,'high')*np.exp(-t/d)*np.minimum(1,t*300)
def ep(m,d,v=1):
    t=T(d); f=mid(m); x=sum(np.sin(2*np.pi*f*q*t+1.1*np.exp(-t*5)*np.sin(2*np.pi*f*q*t)) for q in (.9985,1.0015))*.5+.12*np.exp(-t*14)*np.sin(2*np.pi*f*7*t)
    return x*np.exp(-t*1.5)*np.minimum(1,t*180)*np.clip((d-t)/.12,0,1)*v
def bas(m,d): t=T(d); f=mid(m); return np.tanh(1.5*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t)))*np.minimum(1,t*90)*np.exp(-t*1.4)*np.clip((d-t)/.06,0,1)
dr=np.zeros(N);ke=np.zeros(N);ba=np.zeros(N);rm=np.zeros(N)
CH=[(38,(65,69,72,76)),(43,(65,69,71,76)),(36,(64,67,71,74)),(45,(64,67,72,76)),(38,(65,69,72,76)),(36,(64,67,71,74))]
for i,(m,c) in enumerate(CH):
    t0=i*4*b
    for j,n in enumerate(c): put(ke,t0+j*.014,ep(n,4*b*.98,.20)); (i<5) and put(ke,t0+2.5*b+j*.01,ep(n,1.4*b,.10))
    if i: put(ba,t0,bas(m,1.6*b),.5); (i<5) and put(ba,t0+2.5*b,bas(m,1.3*b),.38)
put(ba,2*b,bas(38,1.9*b),.5)
for k in range(2,22):
    if k%2==0: put(dr,k*b,kick(),.85)
    else: put(rm,k*b,rim(),.42)
    if k%4==1: put(dr,(k+.5)*b,kick(),.45)
    for q in (0,.5): put(dr,(k+q+(.03 if q else 0))*b,shk(),.13 if q else .08)
for h in range(6): put(rm,(18+h*.5)*b,rim(),.38+.05*h)
put(dr,22*b,kick(),1.0); put(ba,22*b,bas(36,2*b),.6)
for q,n in [(2,81),(3.5,79),(4,76),(6,77),(7.5,76),(8,74),(10,79),(11.5,76),(12,72),(14,76),(15,79),(16,81),(17,77),(18,81),(20,79)]: put(ke,q*b,ep(n,1.6*b,.12))
cr=fl(r.normal(size=N),[800,6000],'band')*.0035
for _ in range(110): put(cr,r.uniform(0,L-.02),fl(r.normal(size=300),2000,'high')*np.exp(-np.arange(300)/40),r.uniform(.01,.035))
tl=T(1.3); o=[]
for ir in 'lr':
    R=fftconvolve(ke*.8+rm*.5,fl(r.normal(size=len(tl)),[250,5000],'band')*np.exp(-tl*4.5))[:N]; R/=np.abs(R).max(); o.append(fl(ke,6500,'low')*.95+R*.13+dr*.62+rm*.5+ba*.42+cr)
x=np.tanh(np.stack(o,1)*1.35); x*=.89/np.abs(x).max(); e=np.ones(N); n=int(1.5*b*sr); e[-n:]=np.linspace(1,0,n)**1.3; x*=e[:,None]
wavfile.write('knit_track.wav',sr,(x*32767).astype(np.int16)); print(round(L,2),'peak',np.abs(x).max().round(2),[round(float(np.sqrt((x[i*sr:(i+1)*sr]**2).mean())),2) for i in range(int(L))])
