import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,b=1080,1920,30,.55; N=round(24*b*FPS); rng=np.random.default_rng(1); OUT='/home/user/Testing/raah-content/RAAH_knitwear_reel.mp4'
def word(px,tr):
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',px*3); w=[f.getlength(c) for c in 'RAAH']; t=tr*px*3; tot=int(sum(w)+3*t); im=Image.new('L',(tot+6,int(px*3*1.1)),0); d=ImageDraw.Draw(im); x=0
    for c,q in zip('RAAH',w): d.text((x,0),c,255,font=f); x+=q+t
    im=im.crop(im.getbbox()); return np.array(im.resize((im.width//3,im.height//3),Image.LANCZOS)).astype(np.float32)/255
def over(f,m,cy,al,col=(247,243,236)):
    h,w=m.shape; y=cy-h//2; x=(W-w)//2; a=(m*al)[...,None]; f[y:y+h,x:x+w]=f[y:y+h,x:x+w]*(1-a)+np.float32(col)*a; return f
y,x=np.mgrid[0:H,0:W].astype(np.float32); n=sum(a*cv2.resize(rng.normal(size=(s*16//9+2,s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC) for s,a in ((3,1),(7,.5)))
lt=1.12-.30*np.hypot((x-W*.36)/W,(y-H*.30)/H*1.1); BG=(np.float32([150,133,117])*lt[...,None]+(n/n.std()*1.6)[...,None])     # warm stone, light from top left
C={k:cv2.cvtColor(cv2.imread(f'{k}-c2.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32) for k in ['cable','stripe','cream','checker','light','char']}
def bb(k): a=C[k][...,3]>128; ys,xs=np.where(a); return xs.min(),ys.min(),xs.max(),ys.max()
def lay(base,k,width=None,sc=None,rot=0,foc=None,dst=(540,960),lift=0.,shade=1):
    x0,y0,x1,y1=bb(k); s=sc or width/(x1-x0); foc=foc or ((x0+x1)/2,(y0+y1)/2); im=C[k]; a=im[...,3:]/255; pm=np.dstack([im[...,:3]*a,a])
    M=cv2.getRotationMatrix2D((float(foc[0]),float(foc[1])),rot,s); M[:,2]+=[dst[0]-foc[0],dst[1]-foc[1]-lift]
    o=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_CUBIC if s>.95 else cv2.INTER_AREA); al=np.clip(o[...,3:],0,1); rgb=o[...,:3]
    if s>1.2: rgb=np.clip(rgb+.9*(rgb-cv2.GaussianBlur(rgb,(0,0),2)),0,255)
    q=min(1,s); S=al[...,0]; S4=cv2.resize(S,(W//4,H//4),interpolation=cv2.INTER_AREA)
    for dx,dy,bl,g in ((5,7,1.8,.38),(20,26,6,.34),(46,58,16,.26)):
        u=lift*.6; sh=cv2.GaussianBlur(cv2.warpAffine(S4,np.float32([[1,0,(dx*q+u*.5)/4],[0,1,(dy*q+u+lift)/4]]),(W//4,H//4)),(0,0),bl*q+u/14); base=base*(1-g*cv2.resize(sh,(W,H))[...,None])
    e=np.clip(cv2.GaussianBlur(S,(0,0),16*q),0,1)[...,None]; rim=.80+.20*np.clip((e-.5)*2.3,0,1); g=rgb*rim*np.clip(lt*.99,0,1.06)[...,None]*np.float32([1.0,.985,.965])
    return base*(1-al)+np.clip(g,0,255)*al
O=['cable','char','checker','cream','light','stripe']; tag=word(30,.26); big=word(118,.24)
CL=[('cable',1.75,-10,(520,640)),('cream',1.75,12,(420,640)),('stripe',1.75,-8,(520,860)),('char',1.75,8,(512,330))]
GR=[(300,390),(780,390),(300,960),(780,960),(300,1530),(780,1530)]
E=[46,24,10,3,0]           # frames of a short, soft landing
def still():
    F={}
    for i,k in enumerate(O):
        for j,l in enumerate(E): F['s',i,j]=lay(BG.copy(),k,width=900,dst=(540,950),lift=l)
    for i,(k,s,ro,fo) in enumerate(CL): F['c',i]=lay(BG.copy(),k,sc=s,rot=ro,foc=fo,dst=(540,900))
    g=BG.copy()
    for i,k in enumerate(O): g=lay(g,k,width=405,dst=GR[i]); F['g',i]=g.copy()
    F['e']=over(BG.copy(),big,940,1)
    for q in F:
        if q!='e': F[q]=over(F[q].copy(),tag,150,.95,(70,60,52) if q in (('c',0),('c',2)) else (247,243,236))
    return F
F=still()
if len(sys.argv)>1:
    P=[F['s',i,4] for i in range(6)]+[F['c',i] for i in range(4)]+[F['g',5],F['e']]; r=[cv2.resize(np.clip(p,0,255).astype(np.uint8),(330,587),interpolation=3) for p in P]
    Image.fromarray(np.vstack([np.hstack(r[:6]),np.hstack(r[6:])])).save('prev.jpg',quality=93); sys.exit()
x0,y0,x1,y1=bb('cable'); s=900/(x1-x0); A=cv2.warpAffine(C['cable'][...,3]/255,np.float32([[s,0,540-(x0+x1)/2*s],[0,s,950-(y0+y1)/2*s]]),(W,H)); A4=cv2.resize(A,(W//4,H//4),interpolation=3)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','knit_track.wav','-c:v','libx264','-crf','15','-maxrate','14M','-bufsize','28M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
GN=[rng.normal(0,1.6,(H,W,1)).astype(np.float32) for _ in range(4)]; fb=lambda q:round(q*b*FPS)
for n in range(N):
    if n<fb(2):
        u=n/fb(2); v=u*u*(3-2*u); d=1-v; sh=cv2.GaussianBlur(cv2.warpAffine(A4,np.float32([[1,0,12+30*d],[0,1,15+70*d]]),(W//4,H//4)),(0,0),8+26*d); f=over(BG*(1-.62*v*cv2.resize(sh,(W,H))[...,None]),tag,150,.95*min(1,u*3))
    elif n<fb(14): i=next(i for i in range(5,-1,-1) if n>=fb(2+2*i)); f=F['s',i,min(4,n-fb(2+2*i))]
    elif n<fb(18): f=F['c',next(i for i in range(3,-1,-1) if n>=fb(14+i))]
    elif n<fb(22): f=F['g',next(i for i in range(5,-1,-1) if n>=fb(18+.5*i))]
    else: f=F['e']
    p.stdin.write(np.clip(f+GN[n%4],0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('done',N)
