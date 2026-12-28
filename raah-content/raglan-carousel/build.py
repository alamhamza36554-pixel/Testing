import cv2,numpy as np,os,sys
src=open('c.py').read(); src=src.replace("raah-brown-sherpa-collar-chenille-jacket-","raah-stone-raglan-sweatshirt-").replace("sherpa-carousel/","raglan-carousel/"); src=src.replace("    a=np.clip(cv2.GaussianBlur(cv2.erode(g","    k=max(cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); gg=np.zeros_like(g); cv2.drawContours(gg,[k],-1,1,-1); hol=((gg==1)&(g==0)&(d<9)&(np.abs(x-w/2)>w*.155)&(y>h*.5)).astype(np.uint8); hol=cv2.morphologyEx(hol,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); g=gg\n    a=np.clip(cv2.GaussianBlur(cv2.erode(g")
exec(src[:src.index("with ThreadPoolExecutor(3)")])
from scipy.interpolate import LinearNDInterpolator
im=cv2.imread(B+'model.png'); g=cv2.imread('../grunge/h.jpg')
# shades from the brand's own black hoodie shot
x0,y0,x1,y1=446,258,630,326; q=g[y0:y1,x0:x1]; m=np.zeros(q.shape[:2],np.uint8); P2=np.int32([(5,18),(20,10),(60,8),(92,16),(122,8),(160,6),(180,12),(178,28),(168,52),(140,61),(112,58),(100,40),(92,32),(82,40),(70,58),(42,61),(20,52),(10,34)]); cv2.fillPoly(m,[P2],255); s=1.02; q=cv2.resize(q,None,fx=s,fy=s,interpolation=2); m=cv2.GaussianBlur(cv2.resize(m,(q.shape[1],q.shape[0])),(0,0),1.1).astype(np.float32)[...,None]/255
cx,cy=599,217; X=cx-q.shape[1]//2; Y=cy-q.shape[0]//2; sh=cv2.GaussianBlur(np.pad(m[...,0],12),(0,0),5)[...,None]; R=im[Y-6:Y-6+sh.shape[0],X-12:X-12+sh.shape[1]]; R[:]=(R*(1-.30*sh)).astype(np.uint8); R=im[Y:Y+q.shape[0],X:X+q.shape[1]]; R[:]=(R*(1-m)+np.clip(q.astype(np.float32)*.95,0,255)*m).astype(np.uint8)
cv2.imwrite('raah-stone-raglan-sweatshirt-shades.png',im)
S,a=studio('model'); Sf,_=studio('front'); h,w=S.shape[:2]
NAVY=(52,64,82)
c=cv2.imread('cover-fixed.png').astype(np.float32); c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA); lu=c.mean(2); ch=c.max(2)-c.min(2); rb=cv2.GaussianBlur(c[...,2]-c[...,0],(0,0),1.6); p=((lu>214)&(rb<3.2)).astype(np.uint8); nn,ll,ss,_=cv2.connectedComponentsWithStats(p); keep=np.zeros_like(p)
for k in range(1,nn):
    if ss[k,4]>400 and (ll[:8]==k).any() or ss[k,4]>400 and (ll[:,-6:]==k).any() or ss[k,4]>400 and (ll[:,:6]==k).any() or (ss[k,4]>1500 and lu[ll==k].mean()>238): keep[ll==k]=1
fg=cv2.GaussianBlur(cv2.erode(1-keep,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)[...,None]
def s1():
    L=Image.fromarray(np.asarray(tone(np.full((H,W,3),250,np.float32),0))); d=ImageDraw.Draw(L)
    for XX in (352,800): d.line([(XX,0),(XX,H)],INK,3)
    for YY in (438,1004): d.line([(0,YY),(W,YY)],INK,3)
    tx(d,'COLOUR:',F('Inter-SemiBold',36),(60,72),INK,-1); tx(d,'STONE',F('Inter-Bold',70),(57,110),INK,-3)
    ln=np.asarray(L)[...,::-1].astype(np.float32); inkm=np.clip((235-ln.mean(2))/210,0,1)[...,None]*(1-fg); b=np.clip(c*1.012,0,255); b=b*(1-inkm)+ln*inkm; i=Image.fromarray(np.clip(b,0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(i)
    tx(d,'//WINTER26',F('Inter-Bold',38),(1036,1026),INK,-1,'r'); tx(d,'RAAH',F('Inter-Bold',56),(940,H-114),INK,12,'m'); tx(d,'RAGLAN',F('InterDisplay-Medium',46),(60,H-152),(250,250,250),-1); tx(d,'SWEATSHIRT',F('Inter-BoldItalic',46),(60,H-102),(250,250,250),-1.5); r=np.asarray(i).astype(np.float32).copy(); z=r[112:192,50:300]; k=np.clip((250-z.mean(2,keepdims=True))/230,0,1); r[112:192,50:300]=z*(1-k)+np.float32([122,139,158])*k; i=Image.fromarray(np.clip(r,0,255).astype(np.uint8)); return i
def grid(i,fg,xs,ys):
    L=i.copy(); d=ImageDraw.Draw(L)
    for X in xs: d.line([(X,0),(X,H)],INK,3)
    for Y in ys: d.line([(0,Y),(W,Y)],INK,3)
    A=np.asarray(i).astype(np.float32); B2=np.asarray(L).astype(np.float32); return Image.fromarray((A*fg+B2*(1-fg)).astype(np.uint8))
def white(o): return tone(np.clip(o*1.012,0,255),0)
def s2():
    m=photo2(); fg=cv2.resize(fgmask(m),(W,H),interpolation=cv2.INTER_AREA)[...,None]; i=grid(white(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)),fg,(186,),(1004,)); d=ImageDraw.Draw(i)
    tx(d,'//FIT',F('Inter-Bold',38),(1036,1026),INK,-1,'r'); tx(d,'RAAH',F('Inter-Bold',56),(910,H-114),INK,12,'m'); return i
def photo2():
    m=cv2.imread('/home/user/Testing/raah-content/raglan-carousel/slide2-photo.png'); z=np.zeros(m.shape[:2],np.uint8); f0=m.astype(np.float32); gr=(f0[...,1]>f0[...,2]+6)&(f0[...,1]>f0[...,0]+6); z[560:680,740:880]=(gr[560:680,740:880]*255).astype(np.uint8); z=cv2.dilate(z,np.ones((9,9),np.uint8)); m=cv2.inpaint(m,z,7,cv2.INPAINT_TELEA).astype(np.float32)
    lu=m.mean(2); b=np.clip((m[...,0]-m[...,2]-6)/22,0,1)*np.clip((190-lu)/40,0,1); b[230:570,620:1060]=0; b=cv2.GaussianBlur(b,(0,0),1.2)[...,None]; m=m*(1-b)+(lu[...,None]*1.10*np.float32([1.205,.965,.80])+3)*b
    return np.clip(m*1.01,0,255)
def fgmask(c,s=3.2,l=214):
    lu=c.mean(2); rb=cv2.GaussianBlur(c[...,2]-c[...,0],(0,0),2.4); p=((lu>l)&(rb<s)).astype(np.uint8); n,L,S,_=cv2.connectedComponentsWithStats(p); k=np.zeros_like(p); e=set(np.unique(np.r_[L[0],L[:,0],L[:,-1]]))
    for q in range(1,n):
        if q in e and S[q,4]>300 or (S[q,4]>2500 and lu[L==q].mean()>238): k[L==q]=1
    return cv2.GaussianBlur(cv2.erode(1-k,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.1)[...,None]
def s3():
    big=cv2.imread('/home/user/Testing/raah-content/raglan-carousel/slide3-photo.png'); f=big.astype(np.float32); lu=f.mean(2); b=np.clip((f[...,0]-f[...,2]-6)/22,0,1)*np.clip((190-lu)/40,0,1); b[540:730,820:1160]=0; b=cv2.GaussianBlur(b,(0,0),1.2)[...,None]; f=f*(1-b)+(lu[...,None]*1.08*np.float32([1.205,.965,.80])+3)*b
    c=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA); c=np.clip(c+.35*(c-cv2.GaussianBlur(c,(0,0),1.6)),0,255); u8=np.clip(c,0,255).astype(np.uint8)
    pol=lambda P:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(np.array(P)*16)],1,cv2.LINE_8,4)
    shoe=pol([(250,1188),(334,1186),(356,1206),(359,1288),(334,1306),(302,1322),(288,1360),(242,1382),(190,1380),(172,1364),(175,1336),(205,1300),(233,1262),(243,1222)])|pol([(712,1212),(733,1190),(786,1190),(806,1213),(813,1250),(832,1290),(864,1325),(884,1360),(882,1390),(832,1398),(787,1392),(764,1360),(751,1336),(724,1318),(698,1292),(698,1250)])
    cube=pol([(389,850),(664,850),(664,1122),(389,1119)]); body=pol([(470,372),(640,372),(700,560),(684,640),(676,712),(384,712),(384,660),(400,560)])
    L=c.mean(2); rb=cv2.GaussianBlur(c[...,2]-c[...,0],(0,0),1.6); ch=c.max(2)-c.min(2); p=((L>196)&(ch<20)&(shoe==0)&(cube==0)&(body==0)).astype(np.uint8); n,LL,S,_=cv2.connectedComponentsWithStats(p); bgm=np.zeros_like(p)
    for q in range(1,n):
        if S[q,4]>60: bgm[LL==q]=1
    keep=cv2.GaussianBlur((shoe|cube).astype(np.float32),(0,0),1.0); bn=cv2.GaussianBlur(body.astype(np.float32),(0,0),1.0)
    w=cv2.GaussianBlur(cv2.dilate(bgm,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.0); w=(np.clip(w,0,1)*(1-keep)*(1-bn))[...,None]
    c=c*(1-.02*keep[...,None])
    gs=np.zeros((H,W),np.float32); cv2.ellipse(gs,(262,1378),(112,16),-6,0,360,1,-1); cv2.ellipse(gs,(828,1394),(112,16),8,0,360,1,-1); cv2.ellipse(gs,(527,1124),(168,13),0,0,360,.8,-1); gs=cv2.GaussianBlur(gs,(0,0),13)[...,None]*(1-keep[...,None])
    y,x=np.mgrid[0:H,0:W].astype(np.float32); wall=np.full((H,W,3),251,np.float32)
    P=Image.new('L',(W,H),0); d=ImageDraw.Draw(P); ft=F('Inter-Black',300); tw=sum(ft.getlength(t) for t in 'STONE')-4*13; tx(d,'STONE',ft,((W-tw)/2-2,28),255,-13); T=np.asarray(P).astype(np.float32)[...,None]/255
    paint=wall*(1-T)+np.float32([158,139,122])*T; o=c*(1-w)+paint*np.clip(c/250.,0,1.02)*(1-.10*gs)*w; i=tone(o,0); d=ImageDraw.Draw(i)
    tx(d,'//03',F('Inter-Bold',34),(52,H-92),INK,-1) if 0 else None; tx(d,'RAAH',F('Inter-Bold',50),(540,H-96),INK,11,'m'); return i
def s4():       # colour block closer: giant wordmark behind the figure
    c=cv2.imread('cover-fixed.png').astype(np.float32); fg=fgmask(c); c=c[:,::-1]; fg=fg[:,::-1]; y,x=np.mgrid[0:H,0:W].astype(np.float32); sc=W/1500; ox,oy=-250,20
    M=np.float32([[sc,0,ox],[0,sc,oy]]); A=cv2.warpAffine(fg,M,(W,H),flags=cv2.INTER_AREA)[...,None]; q=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    bg=np.full((H,W,3),250,np.float32); P2=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(P2); f=F('Inter-Black',356); w=sum(f.getlength(t) for t in 'RAAH')-3*14; tx(d,'RAAH',f,((W-w)/2-2,26),(122,139,158),-14)
    b=np.asarray(P2)[...,::-1].astype(np.float32); sh=cv2.GaussianBlur(cv2.warpAffine(A[...,0],np.float32([[1,0,26],[0,1,34]]),(W,H)),(0,0),34)[...,None]; b=b*(1-.16*sh); o=b*(1-A)+np.clip(q,0,255)*A; i=tone(o,0); d=ImageDraw.Draw(i)
    tx(d,'STONE',F('InterDisplay-Medium',44),(52,H-206),INK,-1); tx(d,'RAGLAN',F('Inter-BoldItalic',44),(52,H-156),INK,-1); tx(d,'//WINTER26',F('Inter-Bold',34),(52,H-92),INK,-1); return i
I=[s1(),s2(),s3(),s4()]
for k,i in enumerate(I,1): i.save(f'{OUT}RAAH_raglan_{k}.png')
z=Image.new('RGB',(4*520,694),'#888')
for k,i in enumerate(I): z.paste(i.resize((510,680),Image.LANCZOS),(520*k+5,7))
z.save('prev2.png')
