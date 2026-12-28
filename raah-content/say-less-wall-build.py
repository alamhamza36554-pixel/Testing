import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1350; r=np.random.default_rng(8); im=cv2.imread('h.jpg'); h,w=im.shape[:2]
poly=np.int32([(536,116),(590,150),(638,205),(664,290),(677,400),(668,455),(760,505),(815,560),(858,632),(890,740),(918,850),(900,930),(860,1010),(815,1062),(780,1062),(785,1079),(292,1079),(296,1062),(235,1045),(190,980),(160,900),(156,820),(185,740),(222,635),(262,560),(320,505),(410,462),(401,390),(408,280),(430,205),(480,148)])
m=np.full((h,w),cv2.GC_BGD,np.uint8); a=np.zeros((h,w),np.uint8); cv2.fillPoly(a,[poly],1); m[cv2.dilate(a,np.ones((25,25),np.uint8))>0]=cv2.GC_PR_BGD; m[a>0]=cv2.GC_PR_FGD; m[cv2.erode(a,np.ones((23,23),np.uint8))>0]=cv2.GC_FGD
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); g=((m==1)|(m==3)).astype(np.uint8); g=(cv2.GaussianBlur(g.astype(np.float32),(0,0),2.5)>.5).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(g); g=(l==1+np.argmax(s[1:,4])).astype(np.float32); inv=(1-g).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<4000 and st[i,1]+st[i,3]<h-3: g[l==i]=1
g=cv2.GaussianBlur(cv2.erode(g,np.ones((3,3))),(0,0),.9)
im2=cv2.fastNlMeansDenoising(cv2.cvtColor(im,6),None,5,5,15); G=im2.astype(np.float32)/255; G=cv2.createCLAHE(2.0,(5,5)).apply((G*255).astype(np.uint8)).astype(np.float32)/255; G=np.interp(G,[0,.08,.2,.45,.7,1],[.022,.045,.115,.46,.82,.95]); G=G+.5*(G-cv2.GaussianBlur(G,(0,0),2)); 
def fld(s,sd=0): q=np.random.default_rng(sd).normal(size=(s*5//4+3,s+3)).astype(np.float32); q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC); return q/q.std()
fine=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),.8); fine/=fine.std(); mid=fld(130,2)*.6+fld(320,3)*.8; big=fld(5,4)+.6*fld(14,5)
y,x=np.mgrid[0:H,0:W].astype(np.float32); Z=1500
def tx(n): q=cv2.resize(cv2.imread('wall/'+n),(Z,Z),interpolation=cv2.INTER_AREA); q=np.roll(q,(OFFY,OFFX),(0,1)); return q[:H,:W].astype(np.float32)/255
OFFY,OFFX=0,0
A=tx('d.jpg')[...,::-1]; Nm=tx('n.jpg')[...,::-1]*2-1; HT=tx('h.jpg')[...,0]; HT=(HT-HT.mean())/HT.std()
lum=A.mean(2,keepdims=True); A=lum+(A-lum)*.42; A=np.clip(A*1.02,0,1)                     # keep a hint of brick
Ld=np.float32([-.62,.55,.56]); Ld/=np.linalg.norm(Ld); lit=np.clip((Nm*Ld).sum(2)/Ld[2],0,2.4); lit=.30+.70*lit**1.25
hs=cv2.GaussianBlur(HT,(0,0),1); sha=np.zeros((H,W),np.float32)
for q in range(2,16,2): sha=np.maximum(sha,cv2.warpAffine(hs,np.float32([[1,0,q],[0,1,q]]),(W,H),borderMode=cv2.BORDER_REFLECT)-hs-.10*q)
lit*=1-.55*np.clip(cv2.GaussianBlur(sha,(0,0),1.2),0,1); vig=1.22-.62*np.clip(np.hypot((x-500)/900,(y-560)/1000),0,1)**1.6
wear=.55*mid+.45*fine-1.15*np.clip(HT-cv2.GaussianBlur(HT,(0,0),25),-3,3)+.35*big            # paint misses the pits and joints
C=A.copy()
def ink(C,mask,col,op=.94,th=1.35,soft=.5): k=mask*np.clip((th-wear)/soft,0,1)*op; return C*(1-k[...,None])+np.float32(col)*(1+.05*mid[...,None])*k[...,None]
F=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',s)
def text(t,f,cx,cy,tr=0,sy=1,target=None):
    ws=[f.getlength(c) for c in t]; tot=sum(ws)+tr*(len(t)-1); q=Image.new('L',(int(tot)+80,int(f.size*1.6)),0); d=ImageDraw.Draw(q); X=40
    for c,v in zip(t,ws): d.text((X,20),c,255,font=f); X+=v+tr
    q=q.crop(q.getbbox()); q=q.resize((target or q.width,int(q.height*sy*((target or q.width)/q.width if target else 1))),Image.LANCZOS); o=np.zeros((H,W),np.float32); a=np.array(q).astype(np.float32)/255; y0=int(cy-q.height/2); x0=int(cx-q.width/2); o[y0:y0+q.height,x0:x0+q.width]=a; return o
RED=(.60,.028,.034)
# sprayed red disc behind the head, with a rough brushed edge and drips
cx,cy,R=540,620,372; an=np.arctan2(y-cy,x-cx); rad=np.hypot(x-cx,y-cy); br=np.convolve(np.tile(r.normal(size=720),3),np.hanning(7),'same')[720:1440]; br=br/br.std(); rag=1;e=np.interp((an+np.pi)/(2*np.pi)*719,np.arange(720),br)
disc=np.clip((R+13*e+7*mid-rad)/5,0,1); spray=(r.random((H,W))<np.exp(-np.clip(rad-R,0,None)/42)*.20)*(rad>R-10); disc=np.maximum(disc,cv2.GaussianBlur(spray.astype(np.float32),(0,0),.9)*1.5).clip(0,1)
for q in range(9):
    X=cx+r.uniform(-.93,.93)*R; y0=cy+np.sqrt(max(R*R-(X-cx)**2,0))-14; L=r.uniform(40,210); wd=r.uniform(2.2,5.5); disc=np.maximum(disc,np.clip(wd*(1-.35*np.clip((y-y0)/L,0,1))-np.abs(x-X-1.5*np.sin(y/40)),0,1)*((y>y0)&(y<y0+L)))
T0=text('RAAH',F('Inter-Black',400),540,212,tr=-8,sy=1.18,target=1000); ov=cv2.GaussianBlur(T0,(0,0),13)*(r.random((H,W))<.33); rl=np.maximum(cv2.GaussianBlur(T0,(0,0),1.6),cv2.GaussianBlur(ov.astype(np.float32),(0,0),.8)*.8)
bot=[X for X in range(50,1030,3) if T0[355,X]>.5]
for X in r.choice(bot,13,replace=False): L=r.uniform(30,190); wd=r.uniform(2.4,5); rl=np.maximum(rl,np.clip(wd*(1-.3*np.clip((y-355)/L,0,1))-np.abs(x-X-1.4*np.sin(y/37)),0,1)*((y>345)&(y<355+L)))
C=ink(C,disc,RED,th=1.9)
C=ink(C,rl.clip(0,1),(.045,.045,.05),th=1.95,soft=.45)
# dry black brush strokes coming off the shoulders
def stroke(C,x0,y0,x1,y1,wd,sd):
    t=np.array([x1-x0,y1-y0],np.float32); L=np.hypot(*t); t/=L; u=(x-x0)*t[0]+(y-y0)*t[1]; v=-(x-x0)*t[1]+(y-y0)*t[0]+9*np.sin(u/110+sd); q=np.random.default_rng(sd); hair=cv2.GaussianBlur(q.normal(size=512).astype(np.float32).reshape(1,-1),(0,0),1.1)[0]; hair/=hair.std(); hv=np.interp(v,np.linspace(-wd,wd,512),hair); end=L*(.80+.10*hv); a=np.clip((end-u)/8,0,1)*(u>-6-6*hv)*(np.abs(v)<wd)*np.clip(hv+1.25-1.5*np.clip(u/L,0,1)**2,0,1); return ink(C,a.astype(np.float32),(.05,.05,.055),th=1.6)
yy=np.arange(h)[:,None]; G=np.where((yy>850)&(G>.3),G*.5,G); WH=(.93,.92,.89)
f=F('Inter-Black',98)
for t,cx2,cy2 in (('say',192,500),('less.',192,588)): C=ink(C,cv2.GaussianBlur(text(t,f,cx2,cy2,tr=-4),(0,0),1.1),WH,th=2.2)
for t,cx2,cy2 in (('wear',890,500),('more.',890,588)): C=ink(C,cv2.GaussianBlur(text(t,f,cx2,cy2,tr=-4),(0,0),1.1),WH,th=2.2)
oy=H-h+8; M=np.zeros((H,W),np.float32); T=np.zeros((H,W),np.float32); M[oy:H]=g[:H-oy]; T[oy:H]=G[:H-oy]
C=C*(lit*vig)[...,None]*np.float32([1.02,1,.965]); C*=(1-.62*cv2.GaussianBlur(cv2.warpAffine(M,np.float32([[1,0,34],[0,1,30]]),(W,H)),(0,0),22)*(1-M))[...,None]
dot=np.clip(T+(.012+.05*np.clip(T,0,.8))*fine+.010*mid,0,1); C=C*(1-M[...,None])+(dot[...,None]*np.float32([1,.99,.97]))*M[...,None]
C=np.clip(C+.010*fine[...,None],0,1); Image.fromarray((C*255).astype(np.uint8)).save('post2.png')
