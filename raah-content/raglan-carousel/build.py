import cv2,numpy as np,os,sys
src=open('c.py').read(); src=src.replace("raah-brown-sherpa-collar-chenille-jacket-","raah-stone-raglan-sweatshirt-").replace("sherpa-carousel/","raglan-carousel/"); src=src.replace("    a=np.clip(cv2.GaussianBlur(cv2.erode(g","    k=max(cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); gg=np.zeros_like(g); cv2.drawContours(gg,[k],-1,1,-1); hol=((gg==1)&(g==0)&(d<9)&(np.abs(x-w/2)>w*.155)&(y>h*.5)).astype(np.uint8); hol=cv2.morphologyEx(hol,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); g=gg\n    a=np.clip(cv2.GaussianBlur(cv2.erode(g")
exec(src[:src.index("with ThreadPoolExecutor(3)")])
from scipy.interpolate import LinearNDInterpolator
im=cv2.imread(B+'model.png'); g=cv2.imread('../grunge/h.jpg')
# shades from the brand's own black hoodie shot
x0,y0,x1,y1=446,258,630,326; q=g[y0:y1,x0:x1]; m=np.zeros(q.shape[:2],np.uint8); P2=np.int32([(5,18),(20,10),(60,8),(92,16),(122,8),(160,6),(180,12),(178,28),(168,52),(140,61),(112,58),(100,40),(92,32),(82,40),(70,58),(42,61),(20,52),(10,34)]); cv2.fillPoly(m,[P2],255); s=1.02; q=cv2.resize(q,None,fx=s,fy=s,interpolation=2); m=cv2.GaussianBlur(cv2.resize(m,(q.shape[1],q.shape[0])),(0,0),1.1).astype(np.float32)[...,None]/255
cx,cy=599,217; X=cx-q.shape[1]//2; Y=cy-q.shape[0]//2; sh=cv2.GaussianBlur(np.pad(m[...,0],12),(0,0),5)[...,None]; R=im[Y-6:Y-6+sh.shape[0],X-12:X-12+sh.shape[1]]; R[:]=(R*(1-.30*sh)).astype(np.uint8); R=im[Y:Y+q.shape[0],X:X+q.shape[1]]; R[:]=(R*(1-m)+np.clip(q.astype(np.float32)*.95,0,255)*m).astype(np.uint8)
cv2.imwrite('raah-stone-raglan-sweatshirt-shades.png',im)
S,a=studio('shades'); Sf,_=studio('front'); h,w=S.shape[:2]
def lean(img,al,b0,b1,b2,w0,w1,pw=1.0,sag=0.):       # low camera: near hips large, head far, spine bent back
    gy=np.linspace(0,h-1,90); gx=np.linspace(-60,w+60,60); p=[];q=[]
    b0,b1,b2=map(np.float64,(b0,b1,b2))
    for yy in gy:
        t=(1-yy/(h-1))**pw; c=(1-t)**2*b0+2*(1-t)*t*b1+t*t*b2; d=2*(1-t)*(b1-b0)+2*t*(b2-b1); d/=np.hypot(*d); n=np.array([-d[1],d[0]]); k=w0+(w1-w0)*t
        for xx in gx: p.append(c+n*k*(xx-600)+d*sag*((xx-600)/300)**2*0); q.append((xx,yy))
    I=LinearNDInterpolator(np.array(p),np.array(q),fill_value=-9999); yy,xx=np.mgrid[0:H:3,0:W:3]; f=I(xx,yy).astype(np.float32); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LINEAR)
    o=cv2.remap(img,f[...,0],f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(248,248,248)); A=cv2.remap(al,f[...,0],f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); o=np.clip(o+.7*(o-cv2.GaussianBlur(o,(0,0),1.8)),0,255); return o,A
o,A=lean(S,a[...,0],(205,1650),(345,830),(880,232),1.24,.66)
NAVY=(52,64,82)
def s1():
    bg=np.full((H,W,3),250,np.float32); L=Image.fromarray(np.asarray(tone(bg,0))); d=ImageDraw.Draw(L)
    for XX in (350,726): d.line([(XX,0),(XX,H)],INK,3)
    for YY in (438,1000): d.line([(0,YY),(W,YY)],INK,3)
    tx(d,'COLOUR:',F('Inter-SemiBold',34),(64,150),INK,-1); tx(d,'STONE',F('Inter-Bold',66),(61,186),NAVY,-3)
    b=np.asarray(L)[...,::-1].astype(np.float32); al=A[...,None]; b=b*(1-al)+np.clip(o*1.0,0,255)*al; i=Image.fromarray(np.clip(b,0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(i)
    d.line([(350,1000),(350,H)],INK,3); d.line([(0,1000),(W,1000)],INK,3)
    tx(d,'//WINTER26',F('Inter-Bold',38),(1030,1022),INK,-1,'r'); tx(d,'RAAH',F('Inter-Bold',54),(900,H-112),INK,11,'m'); tx(d,'RAGLAN',F('InterDisplay-Medium',44),(64,H-132),(250,250,250),-1); tx(d,'SWEATSHIRT',F('Inter-BoldItalic',44),(64,H-84),(250,250,250),-1.5); return i
def s2(): i=tone(place(S,1.18,0,(600,700),(540,690)),1); logo(ImageDraw.Draw(i),(248,248,248)); return i
def s3():
    q=cv2.imread(B+'front.png').astype(np.float32)*1.05; i=tone(np.clip(place(q,2.0,-12,(430,360),(500,600)),0,255),0); d=ImageDraw.Draw(i); d.line([(0,1230),(W,1230)],INK,3); d.line([(350,1230),(350,H)],INK,3); tx(d,'//DETAIL',F('Inter-Bold',38),(92,1262),INK,-1); tx(d,'RAAH',F('Inter-Bold',50),(700,H-104),INK,11,'m'); return i
def s4(): i=tone(place(Sf,.92,0,(600,750),(540,690)),0); logo(ImageDraw.Draw(i),INK); return i
I=[s1(),s2(),s3(),s4()]
for k,i in enumerate(I,1): i.save(f'{OUT}RAAH_raglan_{k}.png')
z=Image.new('RGB',(4*520,694),'#888')
for k,i in enumerate(I): z.paste(i.resize((510,680),Image.LANCZOS),(520*k+5,7))
z.save('prev2.png')
