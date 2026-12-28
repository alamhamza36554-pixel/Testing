import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1350; r=np.random.default_rng(8); im=cv2.imread('h.jpg'); h,w=im.shape[:2]
poly=np.int32([(536,116),(590,150),(638,205),(664,290),(677,400),(668,455),(760,505),(815,560),(858,632),(890,740),(918,850),(900,930),(860,1010),(815,1062),(780,1062),(785,1079),(292,1079),(296,1062),(235,1045),(190,980),(160,900),(156,820),(185,740),(222,635),(262,560),(320,505),(410,462),(401,390),(408,280),(430,205),(480,148)])
m=np.full((h,w),cv2.GC_BGD,np.uint8); a=np.zeros((h,w),np.uint8); cv2.fillPoly(a,[poly],1); m[cv2.dilate(a,np.ones((25,25),np.uint8))>0]=cv2.GC_PR_BGD; m[a>0]=cv2.GC_PR_FGD; m[cv2.erode(a,np.ones((23,23),np.uint8))>0]=cv2.GC_FGD
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); g=((m==1)|(m==3)).astype(np.uint8); g=(cv2.GaussianBlur(g.astype(np.float32),(0,0),2.5)>.5).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(g); g=(l==1+np.argmax(s[1:,4])).astype(np.float32); inv=(1-g).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<4000 and st[i,1]+st[i,3]<h-3: g[l==i]=1
g=cv2.GaussianBlur(cv2.erode(g,np.ones((3,3))),(0,0),.9)
im2=cv2.fastNlMeansDenoising(cv2.cvtColor(im,6),None,5,5,15); G=im2.astype(np.float32)/255; G=cv2.createCLAHE(2.0,(5,5)).apply((G*255).astype(np.uint8)).astype(np.float32)/255; G=np.interp(G,[0,.08,.2,.45,.7,1],[.018,.05,.17,.62,.93,1.0]); G=G+.5*(G-cv2.GaussianBlur(G,(0,0),2)); 
def fld(s,sd=0): q=np.random.default_rng(sd).normal(size=(s*5//4+3,s+3)).astype(np.float32); q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC); return q/q.std()
def fld(s,sd=0): q=np.random.default_rng(sd).normal(size=(s*5//4+3,s+3)).astype(np.float32); q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC); return q/q.std()
F=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',s)
def text(t,f,cx,cy,tr=0,sy=1,target=None):
    ws=[f.getlength(c) for c in t]; tot=sum(ws)+tr*(len(t)-1); q=Image.new('L',(int(tot)+80,int(f.size*1.6)),0); d=ImageDraw.Draw(q); X=40
    for c,v in zip(t,ws): d.text((X,20),c,255,font=f); X+=v+tr
    q=q.crop(q.getbbox()); q=q.resize((target or q.width,int(q.height*sy*((target or q.width)/q.width if target else 1))),Image.LANCZOS); o=np.zeros((H,W),np.float32); a=np.array(q).astype(np.float32)/255; y0=int(cy-q.height/2); x0=int(cx-q.width/2); o[y0:y0+q.height,x0:x0+q.width]=a; return o

fine=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),.75); fine/=fine.std(); mid=fld(150,2)*.5+fld(380,3)*.9; mid/=mid.std(); big=fld(5,4)+.6*fld(14,5); y,x=np.mgrid[0:H,0:W].astype(np.float32)
# pale street wall: real plaster relief, bleached to black and white
d=cv2.cvtColor(cv2.resize(cv2.imread('wall/gd.jpg')[200:1800,200:1480],(W,H),interpolation=cv2.INTER_AREA),6).astype(np.float32)/255; nm=cv2.resize(cv2.imread('wall/gn.jpg')[200:1800,200:1480],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1
hp=d-cv2.GaussianBlur(d,(0,0),60); rel=nm[...,2]*-.5+nm[...,1]*.45; P=.845+1.25*hp+.20*(rel-rel.mean())+.018*fine+.018*big
crk=np.abs(fld(9,21)+.55*fld(24,22)+.25*fld(70,23)); gate=np.clip(fld(3,24)*.9-.35,0,1); edge=np.clip(1-np.minimum(x,W-x)/190,0,1); pit=(mid+.5*fine-2.6+1.15*edge*np.clip(big*.5+.6,0,1.3)>0)
P-=np.clip(1-crk/.035,0,1)*gate*.5; P=np.where(pit,P*.30,P); P=np.clip(P,.03,.97); C=np.repeat(P[...,None],3,2)*np.float32([1,.99,.975])
def ink(C,m,col,th=2.0,soft=.4,op=.97,mul=.25): k=m*np.clip((th-mid-.35*fine)/soft,0,1)*op; tex=(1-mul)+mul*P/.85; return C*(1-k[...,None])+np.float32(col)*tex[...,None]*k[...,None]
def star(cx,cy,tips,inner,rough=3.2):          # soft-waisted star, drawn by hand rather than on a grid
    n=len(tips); pts=[]; A=[np.radians(t[0]) for t in tips]
    for i in range(n):
        a0,l0=A[i],tips[i][1]; a1=A[(i+1)%n]+(2*np.pi if i==n-1 else 0); T0=np.array([np.cos(a0),np.sin(a0)])*l0; T1=np.array([np.cos(a1),np.sin(a1)])*tips[(i+1)%n][1]; am=(a0+a1)/2; q=np.array([np.cos(am),np.sin(am)])*inner
        for t in np.linspace(0,1,70)[:-1]: pts.append((1-t)**3*T0+3*(1-t)**2*t*q*1.02+3*(1-t)*t*t*q*1.02+t**3*T1)
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32((np.array(pts)+[cx,cy])*16)],255,cv2.LINE_AA,4); return np.clip((cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.3)-.5+.10*mid*1.0+.05*fine)*rough+.5,0,1)
RED=(.835,.05,.085)
C=ink(C,star(835,235,[(-128,300),(-62,330),(-8,420),(52,250),(118,560),(178,520)],96),RED)
C=ink(C,star(95,1130,[(-96,500),(-38,300),(20,250),(100,330),(196,240)],78),RED)
C=ink(C,star(1010,1190,[(-105,250),(-20,190),(75,240),(160,250)],52),RED)
# black dry-brush burst behind the hood
bx,by=470,560; an=np.arctan2(y-by,x-bx); rd=np.hypot(x-bx,y-by); q=np.random.default_rng(5); t=(an+np.pi)/(2*np.pi)*2400; h1=q.normal(size=2400).astype(np.float32); h2=np.convolve(np.tile(q.normal(size=2400),3),np.hanning(60),'same')[2400:4800]; h2/=h2.std(); lean=1+.42*np.cos(an-np.radians(205))
ln=(235+95*np.interp(t,np.arange(2400),h1)*.55+62*np.interp(t,np.arange(2400),h2))*lean; k=np.clip((ln-rd)/7,0,1); hair=np.interp(t,np.arange(2400),q.random(2400)); k*=np.clip(1.9-1.9*np.clip((rd-150)/190,0,1)-hair*np.clip((rd-120)/120,0,1)*1.2+.25,0,1); C=ink(C,k.astype(np.float32),(.035,.035,.04),th=2.3)
sp=np.zeros((H,W),np.float32)
for _ in range(150): a=q.uniform(2.2,5.2); l=q.uniform(250,470); cv2.circle(sp,(int(bx+np.cos(a)*l),int(by+np.sin(a)*l)),int(max(1,q.exponential(1.8))),1,-1,cv2.LINE_AA)
C=ink(C,sp,(.04,.04,.045))
yy=np.arange(h)[:,None]; G=np.where((yy>850)&(G>.34),G*.55,G); oy=H-h+8; M=np.zeros((H,W),np.float32); T=np.zeros((H,W),np.float32); M[oy:H]=g[:H-oy]; T[oy:H]=G[:H-oy]
C*=(1-.34*cv2.GaussianBlur(cv2.warpAffine(M,np.float32([[1,0,14],[0,1,16]]),(W,H)),(0,0),16)*(1-M))[...,None]; T=np.clip(T+(.02+.09*np.clip(T,0,.7))*fine,0,1); C=C*(1-M[...,None])+T[...,None]*M[...,None]
def neon(C,t,cx,cy,c0,c1,sz=196):
    m=text(t,F('InterDisplay-Medium',sz),cx,cy,tr=-sz*.075); u=np.clip((y-cy+sz*.4)/(sz*.8),0,1)[...,None]; col=np.float32(c0)*(1-u)+np.float32(c1)*u; gl=cv2.GaussianBlur(m,(0,0),26)[...,None]; C=C*(1-.62*gl.clip(0,1))+col*.62*gl.clip(0,1); return C*(1-m[...,None])+col*m[...,None]
V=((.50,.06,1.0),(.42,.02,.98)); K=((1.0,.50,.47),(1.0,.70,.70))
C=neon(C,'say',212,520,*V); C=neon(C,'less',212,700,*V); C=neon(C,'wear',860,520,*K); C=neon(C,'more',846,700,*K)
m=text('RAAH',F('Inter-Black',58),540,96,tr=20); C=C*(1-m[...,None])+np.float32([.05,.05,.055])*m[...,None]
Image.fromarray((np.clip(C,0,1)*255).astype(np.uint8)).save('post3.png')
