import numpy as np
src=open('/tmp/claude-0/s/200256149982/scratchpad/bh/music.py').read(); src=src.replace('L=14.0','L=24*.476').replace('default_rng(3)','default_rng(11)'); exec(src[:src.index('KT=')])
b=.476
K=[4,5.5,6,7.5,8,9.5,10,11.5,12,13.5,14,15.5,16,17,18,19,20,21.5,22]; NT=[33,33,36,36,31,31,33,33,29,29,31,31,33,36,38,40,33,33,33]
for i,(k,n) in enumerate(zip(K,NT)):
    put(dr,k*b,kick(),1.0); e=(K[i+1] if i+1<len(K) else 24)-k; put(ba,k*b,bass(mid(n),min(e*b,1.0)),.8)
for k in range(5,22,2): put(cl,k*b,clap(),.8)
for k in np.arange(4,22,.5): put(dr,k*b,hat(.025),.30 if k%1 else .20)
for k0 in (7.5,11.5,15.5,19.5):
    for j in range(4): put(dr,(k0+j*.125)*b,hat(.016),.13+.04*j)
for k in (0,2): put(ba,k*b,bass(mid(33),1.8*b),.28); put(dr,k*b,kick(),.5)
for j in range(12): put(dr,(3+j/12)*b,hat(.014),.05+.02*j)
pl=[(0,69),(1,72),(1.5,76),(2,81),(3,79)]+[(4+q,n) for q,n in ((0,69),(.75,72),(1.5,76),(2.5,74),(3.5,72),(4,67),(4.75,72),(5.5,76),(6,81),(7,79),(8,69),(8.75,72),(9.5,77),(10,76),(11,74),(12,69),(13,72),(14,74),(15,76),(16,81))]
for q,n in pl: put(me,q*b,bell(mid(n-12),.9),.30 if q>=4 else .20)
tt=T(L)
for a,z,ch in ((0,8,(57,60,64)),(8,12,(55,60,64)),(12,16,(53,57,60)),(16,24,(57,60,64))):
    a*=b;z*=b; m=((tt>=a)&(tt<z)); e=np.clip((tt-a)/.12,0,1)*np.clip((z-tt)/.12,0,1)*m
    for c in ch:
        for d in (-.12,.1): pad+=(2*((tt*mid(c+d))%1)-1)*e*.05
pad=flt(pad,900,'low'); n=int(sr*4*b); put(pad,0,flt(r.normal(size=n),[500,6000],'band')*np.linspace(0,1,n)**3*.35)
duck=np.ones(N)
for k in K: i=int(k*b*sr); n=min(int(.24*sr),N-i); duck[i:i+n]=np.minimum(duck[i:i+n],.25+.75*np.linspace(0,1,n)**1.5)
gap=np.ones(N); gap[int((4*b-.06)*sr):int(4*b*sr)]=0
tl=T(1.4); wet=me+cl*.35+pad*.3; out=[]
for _ in 'lr':
    rv=fftconvolve(wet,flt(r.normal(size=len(tl)),[300,6500],'band')*np.exp(-tl*4))[:N]; rv/=np.abs(rv).max(); out.append(((me*.8+pad)*duck+rv*.18*duck+dr*.85+cl*.55+ba*.62*np.where(duck<.5,.8,1))*gap)
x=np.tanh(np.stack(out,1)*1.25); x*=.89/np.abs(x).max(); f=np.ones(N); i=int(22.4*b*sr); f[i:]=np.linspace(1,0,N-i)**1.4; x*=f[:,None]
wavfile.write('knit_track2.wav',sr,(x*32767).astype(np.int16)); print('len',round(L,2),[round(float(np.sqrt((x[i*sr:(i+1)*sr]**2).mean())),2) for i in range(int(L))])
