import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/200256149982/scratchpad/'; k=2; W,H=1080*k,1350*k
rd=lambda f:np.array(Image.open(S+f).convert('RGB')).astype(np.float32)
SRC=[('knit/cable-front.png',(265,755,750,1195)),('car/raah-charcoal-acid-wash-hoodie-front.png',(245,275,835,775)),('car/raah-stone-raglan-sweatshirt-front.png',(395,430,805,1000)),('site/glossy-front.webp',(262,500,925,1185))]
y,x=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.float32([214,214,213])*(1.05-.20*np.clip(np.hypot((x-W*.38)/W,(y-H*.30)/H),0,1))[...,None]
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'; f=ImageFont.truetype(F,1000)
DW,DH=452*k,524*k; GX,GY=24*k,30*k; X0=(W-2*DW-GX)//2; Y0=118*k; POS=[(X0,Y0),(X0+DW+GX,Y0),(X0,Y0+DH+GY),(X0+DW+GX,Y0+DH+GY)]
Ld=np.float32([-.50,-.62,.60]); Ld/=np.linalg.norm(Ld); o=bg.copy()
for n,(ch,(fn,b),(px,py)) in enumerate(zip('2027',SRC,POS)):
    bb=f.getbbox(ch); i=Image.new('L',(bb[2]-bb[0],bb[3]-bb[1]),0); ImageDraw.Draw(i).text((-bb[0],-bb[1]),ch,255,font=f); g=np.array(i.resize((DW,DH),Image.LANCZOS))
    pad=60*k; m=np.zeros((DH+2*pad,DW+2*pad),np.uint8); m[pad:-pad,pad:-pad]=g; m=cv2.GaussianBlur(m,(0,0),7*k); m=((m>127)*255).astype(np.uint8)                      # soft sewn corners
    d=cv2.distanceTransform(m,cv2.DIST_L2,5)/k; a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.1*k)
    t=np.clip(d/34,0,1); h=np.sqrt(1-(1-t)**2)*34; groove=np.exp(-((d-15)/3.0)**2)*5.0; h=cv2.GaussianBlur((h-groove).astype(np.float32),(0,0),2.2*k)*k
    gx=cv2.Sobel(h,5,1,0,ksize=3)/8; gy=cv2.Sobel(h,5,0,1,ksize=3)/8; nz=1/np.sqrt(gx*gx+gy*gy+1); L=(-gx*Ld[0]-gy*Ld[1]+Ld[2])*nz/Ld[2]
    c=rd(fn)[b[1]:b[3],b[0]:b[2]]; hh,ww=m.shape; s=max(hh/c.shape[0],ww/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); cy,cx=(c.shape[0]-hh)//2,(c.shape[1]-ww)//2; c=c[cy:cy+hh,cx:cx+ww]; c=np.clip(c+[.9,.25,.8,.15][n]*(c-cv2.GaussianBlur(c,(0,0),2.6)),0,255)
    rr=np.random.default_rng(n); fz=cv2.GaussianBlur(rr.normal(size=(hh,ww)).astype(np.float32),(0,0),1.0); fz/=fz.std(); c=c*(1+[.018,.03,.025,.0][n]*fz)[...,None]
    if n==0: c=c*.97; 
    li=np.clip(.30+.70*L,.25,1.45); c=c*li[...,None]
    if n==3: v=np.clip(L-1.12,0,1)**1.3; c=c+(v*150)[...,None]
    # topstitch
    st=np.zeros((hh,ww),np.float32); cs,_=cv2.findContours((d>15).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
    for q in cs:
        q=q[:,0].astype(np.float32); q=np.stack([np.convolve(np.r_[q[-9:,j],q[:,j],q[:9,j]],np.ones(19)/19,'valid') for j in (0,1)],1); u=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; 
        for z in np.arange(0,u[-1]-9*k,15*k): p=[(int(np.interp(e,u,q[:,0])*8),int(np.interp(e,u,q[:,1])*8)) for e in (z,z+9*k)]; cv2.line(st,p[0],p[1],1.0,3*k-1,cv2.LINE_AA,3)
    sd=cv2.GaussianBlur(np.roll(st,(2*k,1*k),(0,1)),(0,0),1.1*k); col=np.float32([[196,194,189],[176,174,170],[70,82,99],[150,150,150]][n]); c=c*(1-.55*sd)[...,None]; c=c*(1-st*.92)[...,None]+col*(st*.92*np.clip(li,.6,1.1))[...,None]
    X,Y=px-pad,py-pad; r=o[Y:Y+hh,X:X+ww]
    big=np.zeros((H,W),np.float32); big[Y:Y+hh,X:X+ww]=a
    for dx,dy,bl,op in ((5,7,5,.42),(20,26,18,.34),(44,56,46,.22)): o*=(1-op*cv2.GaussianBlur(cv2.warpAffine(big,np.float32([[1,0,dx*k],[0,1,dy*k]]),(W,H)),(0,0),bl*k))[...,None]
    r=o[Y:Y+hh,X:X+ww]; o[Y:Y+hh,X:X+ww]=r*(1-a[...,None])+np.clip(c,0,255)*a[...,None]
g=np.random.default_rng(9).normal(0,1.5,(H,W,1)).astype(np.float32); i=Image.fromarray(np.clip(o+g,0,255).astype(np.uint8)); dr=ImageDraw.Draw(i)
def sp(t,fn,s,tr,cx,cy,col,al='m'):
    q=ImageFont.truetype('/usr/share/fonts/opentype/inter/'+fn,int(s*k)); w=sum(q.getlength(c) for c in t)+tr*k*(len(t)-1); X=cx*k-(w/2 if al=='m' else w if al=='r' else 0)
    for c in t: dr.text((X,cy*k),c,col,font=q,anchor='lm'); X+=q.getlength(c)+tr*k
INK=(20,20,20); sp('RAAH','Inter-Bold.otf',42,11,540,62,INK); sp('Happy New Year','InterDisplay-Medium.otf',36,0,540,1286,INK)
i.resize((1080,1350),Image.LANCZOS).save('p.png')
