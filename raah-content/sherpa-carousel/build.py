import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1440; B='raah-brown-sherpa-collar-chenille-jacket-'; OUT='/home/user/Testing/raah-content/sherpa-carousel/'
import os; os.makedirs(OUT,exist_ok=True)
def studio(n):          # turn the grey set white without touching the garment
    im=cv2.imread(B+n+'.png'); h,w=im.shape[:2]; f=im.astype(np.float32); y,x=np.mgrid[0:h,0:w].astype(np.float32); b=np.zeros((h,w),bool); b[:int(h*.5),:int(w*.13)]=1; b[:int(h*.5),int(w*.87):]=1; b[:25]=1
    A=lambda s:np.stack([np.ones(s.sum()),x[s]/w,y[s]/h,(x[s]/w)**2,(y[s]/h)**2],1); al=np.ones((h,w),bool); bg=np.stack([(A(al)@np.linalg.lstsq(A(b),f[...,c][b],rcond=None)[0]).reshape(h,w) for c in range(3)],2)
    d=np.abs(f-bg).max(2); s=cv2.morphologyEx((d>(30 if n=='front' else 22)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); N,l,st,_=cv2.connectedComponentsWithStats(s); s=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    m=np.where(s>0,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype(np.uint8); m[cv2.erode(s,np.ones((19,19),np.uint8))>0]=1; m[cv2.dilate(s,np.ones((19,19),np.uint8))==0]=0; cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); g=((m==1)|(m==3)).astype(np.uint8)
    inv=1-g; N,l,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,N):
        if st[i,4]<900: g[l==i]=1
    a=np.clip(cv2.GaussianBlur(cv2.erode(g,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.6),0,1)[...,None]; wh=np.clip(f/bg,0,1.0); wh=np.clip(wh/(.80 if n=='front' else .90),0,1); wh=np.where(y>h*.8,1.0,1.0)[...,None]*wh; soft=cv2.GaussianBlur(a[...,0],(0,0),14)[...,None]; wh=np.maximum(wh,np.where(soft<.10,1.,0)); wh=np.where((y>h*.80)[...,None],1.,wh)*248; out=wh*(1-a)+np.clip(f*1.07+2,0,255)*a
    return out.astype(np.float32),a
def place(im,s,rot,foc,dst):
    M=cv2.getRotationMatrix2D(foc,rot,s); M[:,2]+=[dst[0]-foc[0],dst[1]-foc[1]]; o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(248,248,248)); o=o+.7*(o-cv2.GaussianBlur(o,(0,0),1.8)); return np.clip(o,0,255)
y,x=np.mgrid[0:H,0:W].astype(np.float32)
def tone(o,grad):
    v=1-.045*np.clip(np.hypot((x-540)/760,(y-620)/900),0,1.3)**2; o=o*v[...,None]
    if grad: k=np.clip((y-H*.60)/(H*.40),0,1)**1.2*.96; o=o*(1-k[...,None])+np.float32([14,14,14])*k[...,None]
    o=o+np.random.default_rng(1).normal(0,1.6,(H,W,1)); return Image.fromarray(np.clip(o,0,255).astype(np.uint8)[...,::-1])
P='/usr/share/fonts/opentype/inter/'; F=lambda n,s:ImageFont.truetype(P+n+'.otf',s); INK=(17,17,17); BR=(84,62,46)
def tx(d,t,f,xy,fill,tr=0,anchor='l'):
    w=sum(f.getlength(c) for c in t)+tr*(len(t)-1); X=xy[0]-(w/2 if anchor=='m' else w if anchor=='r' else 0)
    for c in t: d.text((X,xy[1]),c,fill,font=f); X+=f.getlength(c)+tr
def logo(d,fill): tx(d,'RAAH',F('Inter-Bold',50),(540,H-104),fill,11,'m')
with ThreadPoolExecutor(3) as e: S=dict(zip(('model','model-back','front'),e.map(studio,('model','model-back','front'))))
def s1():
    i=tone(place(S['model'][0],1.20,-16,(512,640),(600,640)),0); d=ImageDraw.Draw(i); WT=(250,250,250)
    for X in (300,948): d.line([(X,0),(X,H)],INK,3)
    for Y in (330,1040): d.line([(0,Y),(W,Y)],INK,3)
    tx(d,'COLOUR:',F('Inter-SemiBold',34),(44,110),INK,-1); tx(d,'BROWN',F('Inter-Bold',62),(42,146),BR,-3); tx(d,'//WINTER26',F('Inter-Bold',38),(44,352),INK,-1)
    tx(d,'SHERPA',F('InterDisplay-Medium',46),(530,1064),WT,-1); tx(d,'COLLAR JACKET',F('Inter-BoldItalic',44),(530,1114),WT,-1.5); logo(d,WT); return i
def s2(): i=tone(place(S['model-back'][0],1.34,0,(512,700),(540,730)),1); logo(ImageDraw.Draw(i),(248,248,248)); return i
def s3(): i=tone(place(S['model'][0],.98,0,(512,1536),(540,H+10)),1); logo(ImageDraw.Draw(i),(248,248,248)); return i
def s4():
    i=tone(place(S['front'][0],1.95,9,(500,470),(540,640)),0); d=ImageDraw.Draw(i); d.line([(318,0),(318,150)],INK,3); tx(d,'//DETAIL',F('Inter-Bold',36),(48,72),INK,-1); logo(d,(248,248,248)); return i
I=[s1(),s2(),s3(),s4()]
for k,i in enumerate(I,1): i.save(f'{OUT}RAAH_sherpa_{k}.png')
o=Image.new('RGB',(4*520,694),'#888')
for k,i in enumerate(I): o.paste(i.resize((510,680),Image.LANCZOS),(520*k+5,7))
o.save('prev.png')
