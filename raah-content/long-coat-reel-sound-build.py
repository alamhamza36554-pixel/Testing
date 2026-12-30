import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,B=1080,1920,25,12; OUT='/home/user/Testing/raah-content/RAAH_long_coat_reel.mp4'
SRC={'k':('31004382',2160,3840,50),'c':('7237247',2160,4096,25),'g':('17574673',1080,1920,29.97)}
# beats, clip, start, speed, (left, top, height) as fractions of the source frame; crops start below the chin
# cut points measured from the sound: thumps in the slow half, then kick / snare after the drop at 6.77 s
C=[0,1.73,3.00,4.27,5.83,6.77,7.42,7.73,8.05,8.52,8.99,9.31,9.78,10.25,10.58,11.22,11.51,11.85,12.47,14.88]
Z=[('k',8.50,.36,(.31,.30,.52)),('c',22.55,.50,(.17,.315,.685)),('k',10.60,.36,(.37,.31,.46)),('c',26.05,.45,(.13,.36,.60)),('k',9.45,.36,(.36,.43,.36)),
   ('g',.60,.834,(.12,.05,.78)),('c',8.95,1,(.12,.40,.56)),('k',4.60,.5,(.0,.0,1.0)),('g',11.02,.834,(.25,.26,.72)),('c',33.25,1,(.10,.455,.545)),('k',6.30,.5,(.18,.24,.62)),
   ('g',13.96,.834,(.30,.42,.57)),('c',4.36,1,(.24,.40,.60)),('g',1.99,.30,(.0,.10,.57)),('k',11.45,.5,(.36,.31,.44)),('c',41.2,1,(.12,.50,.50)),('c',26.95,1,(.12,.36,.60)),('c',12.95,1,(.05,.36,.62)),('k',12.30,.5,(.0,.0,1.0))]
fr=[int(round(c*FPS)) for c in C]; S=[(fr[i+1]-fr[i],)+Z[i] for i in range(len(Z))]; B=1
T0=np.cumsum([0]+[s[0]*B for s in S]); N=int(T0[-1])
def read(*a):
    import os,hashlib
    k='cache/'+hashlib.md5(repr(a).encode()).hexdigest()+'.npy'
    if not os.path.exists(k): np.save(k,np.array(_read(*a)))
    return list(np.load(k))
def _read(s,t,n,sp,box):
    f,w,h,fr=SRC[s]; l,tp,hh=box; ch=int(h*hh)//2*2; cw=min(int(ch*9/16)//2*2,w); ch=min(ch,int(cw*16/9)//2*2); x=min(int(l*w),w-cw)//2*2; y=min(int(tp*h),h-ch)//2*2
    slow=f',minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1' if fr*sp<FPS*.95 else f',fps={FPS}'
    p=subprocess.run(['ffmpeg','-loglevel','error','-threads','2','-ss',str(max(t-.12,0)),'-i',f+'.mp4','-t',str(n/FPS+.6/sp),'-vf',f'crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos,setpts=(PTS-STARTPTS)/{sp}{slow}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,check=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,H,W,3); k=int(round(min(t,.12)/sp*FPS)); return [F[min(k+i,len(F)-1)] for i in range(n)]
def grade(f,s):
    f=f.astype(np.float32)/255; l=(f@np.float32([.11,.59,.30]))[...,None]; b,g,r=f[...,0:1],f[...,1:2],f[...,2:3]
    if s=='k': f=l+(f-l)*.16; f=f*np.float32([1.025,1,.985]); f=np.where(l<.45,f*(.80+.45*l),f)     # print bag and hat settle into the black coat
    if s=='c': f=l+(f-l)*.86; f=f*np.float32([1.0,1.0,1.0])*1.05
    if s=='g': warm=np.clip(1-(g-r-.02)*14,0,1); warm=cv2.GaussianBlur(warm,(0,0),3)[...,None] if warm.ndim==3 else warm; f=l+(f-l)*(1.05-.95*warm.reshape(H,W,1)); f=f*1.13
    f=np.clip(f,0,1.15); f=np.clip(f*1.03-.012,0,1); return f*f*(3-2*f)*.30+f*.70
rg=np.random.default_rng(5); FL=[(rg.uniform(0,W+200,n),rg.uniform(0,H+100,n),rg.uniform(a,b,n),v,bl,al,rg.uniform(0,6.28,n)) for n,a,b,v,bl,al in ((130,1.7,3.0,3.4,1.5,.62),(60,3.4,6.0,6.0,2.8,.60),(12,10,19,10.5,9,.40))]
def snow(n):
    o=np.zeros((H,W),np.float32)
    for x,y,r,v,bl,al,ph in FL:
        q=np.zeros((H,W),np.float32); X=(x-n*v*.28+9*np.sin(n*.05+ph))%(W+200)-100; Y=(y+n*v)%(H+100)-50
        for a,b,c in zip(X,Y,r): cv2.circle(q,(int(a*8),int(b*8)),int(c*8),1.0,-1,cv2.LINE_AA,3)
        if bl>4: q=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),bl/4),(W,H))
        else: q=cv2.GaussianBlur(q,(0,0),bl)
        o=np.maximum(o,q*al)
    return o[...,None]
def txt(L):
    i=Image.new('L',(W,H),0); d=ImageDraw.Draw(i)
    for t,fn,s,tr,y in L:
        f=ImageFont.truetype('/usr/share/fonts/opentype/inter/'+fn,s); x=540-(sum(f.getlength(c) for c in t)+tr*(len(t)-1))/2
        for c in t: d.text((x,y),c,255,font=f,anchor='lm'); x+=f.getlength(c)+tr
    return np.array(i).astype(np.float32)[...,None]/255
def seg(a):
    i,pv=a; cv2.setNumThreads(1); b,s,t,sp,box=S[i]; n=b*B; F=read(s,t,n,sp,box); TAG=txt([('RAAH','Inter-Bold.otf',36,12,1770)]); SH=np.clip(cv2.GaussianBlur(TAG,(0,0),13)*2.6,0,.62)[...,None]; END=txt([('RAAH','Inter-Bold.otf',132,46,1420),('The Long Coat','InterDisplay-Medium.otf',54,1,1560)]); out=[]
    P=range(n) if not pv else (n//5,int(n*.8))
    for j in P:
        g=grade(F[j],s); u=0
        if i==len(S)-1: u=np.clip((j-16)/5,0,1); u=u*u*(3-2*u)
        w=snow(int(T0[i])+j); g=1-(1-g)*(1-w)
        if i==len(S)-1: g=g*(1-END*u)+.055*END*u
        ink=1.; g=g*(1-SH*(1-u)); g=g*(1-TAG*.9*(1-u))+TAG*.9*(1-u)*ink; r=np.random.default_rng(900*i+j); gr=cv2.resize(r.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H))[...,None]; out.append(np.clip((g+gr*.008)*255,0,255).astype(np.uint8))
    if pv: return np.hstack([cv2.resize(o,(243,432),interpolation=cv2.INTER_AREA) for o in out])
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'seg2/{i:02d}.mp4'],stdin=subprocess.PIPE)
    for o in out: p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=='__main__':
    pv=sys.argv[1]=='prev'; ids=[int(x) for x in sys.argv[2:]] or list(range(len(S)))
    with ProcessPoolExecutor(4) as e: R=list(e.map(seg,[(i,pv) for i in ids]))
    if pv: R+=[np.zeros_like(R[0])]*(-len(R)%4); cv2.imwrite('pv2.png',np.vstack([np.hstack(R[k:k+4]) for k in range(0,len(R),4)])); sys.exit()
    print(ids,sum(R))
