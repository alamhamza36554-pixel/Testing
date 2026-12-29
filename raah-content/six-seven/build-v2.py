import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
D='/home/user/Testing/raah-content/six-seven/'; K=1.5; CW,CH=2100,2625; OX,OY=22,314      # canvas = 1400x1750 in photo units
P=np.array(Image.open(D+'photo.png').convert('RGB').resize((1620,2160),Image.LANCZOS)).astype(np.float32); M=np.array(Image.open('mask.png').resize((1620,2160),Image.LANCZOS)).astype(np.float32)/255
poly=lambda pts,b:cv2.GaussianBlur(cv2.fillPoly(np.zeros((2160,1620),np.float32),[np.int32(np.array(pts)*K)],1.0),(0,0),b)
M=np.clip((M-.35)/.45,0,1)
old=poly([(800,40),(1090,40),(1090,575),(1010,528),(935,497),(893,481),(850,464),(800,426)],1.2); body=M*(1-old)
arm=poly([(8,632),(92,628),(232,656),(290,692),(352,752),(408,812),(424,862),(400,905),(336,900),(262,866),(196,806),(142,752),(92,730),(8,690)],2.0); near=poly([(8,600),(330,600),(330,960),(8,960)],26)
hand=cv2.fillPoly(np.zeros((2160,1620),np.float32),[np.int32(np.array([(8,632),(92,628),(236,656),(240,735),(150,740),(8,700)])*K)],1.0); sk=np.clip((P[...,0]-P[...,2]-14)/22,0,1)*np.clip((P[...,0]-70)/40,0,1); sk=cv2.morphologyEx(sk,cv2.MORPH_CLOSE,np.ones((9,9)))
sleeve=poly([(146,742),(228,660),(290,692),(352,752),(408,812),(424,862),(400,905),(336,900),(262,866),(196,806)],1.6); A=np.maximum(cv2.GaussianBlur(sk*hand,(0,0),1.0),sleeve)
def put(img,a,T): return cv2.warpAffine(np.dstack([img*a[...,None],a]),T,(CW,CH),flags=cv2.INTER_CUBIC)
T0=np.float32([[1,0,OX*K],[0,1,OY*K]]); L0=put(P,body,T0)
s,th=1.0,np.radians(-9); c,q=np.cos(th),np.sin(th); ex,ey=372*K,852*K; tx,ty=(992+OX)*K,(596+OY)*K; F=np.array([[-1,0],[0,1]]); R=np.array([[c,-q],[q,c]])@F*s; T1=np.float32(np.c_[R,np.array([tx,ty])-R@np.array([ex,ey])]); L1=put(P,A,T1)
# real painted wall, muted slate, lit by one lamp
w=cv2.cvtColor(cv2.imread('wd.jpg'),4).astype(np.float32)/255; n=cv2.imread('wn.jpg').astype(np.float32)/127.5-1; z=1900; w=cv2.resize(w,(z,z),interpolation=cv2.INTER_AREA); n=cv2.resize(n,(z,z),interpolation=cv2.INTER_AREA); w=np.tile(w,(2,2,1))[:CH,:CW]; n=np.tile(n,(2,2,1))[:CH,:CW]
l=w.mean(2); l=l/cv2.GaussianBlur(l,(0,0),160)*.5; l=l*np.clip(1+.75*n[...,1]-.45*n[...,2],.35,1.7); y,x=np.mgrid[0:CH,0:CW].astype(np.float32); v=1.12-.75*np.clip(np.hypot((x-1000)/1500,(y-1050)/1750),0,1.2)**1.5; W=(l*v)[...,None]*np.float32([74,94,112])*1.75; W=cv2.GaussianBlur(W,(0,0),1.6)
al=np.clip(L0[...,3]+L1[...,3],0,1)
for dx,dy,b,k in ((-34,20,20,.50),(-70,50,60,.35)): W*=(1-k*cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(CW,CH)),(0,0),b))[...,None]
o=W*(1-L0[...,3:])+L0[...,:3]; o=o*(1-L1[...,3:])+L1[...,:3]
# film response: softer flash, open blacks, cooler shadows
o=np.clip(o,0,255)/255; g=o.mean(2,keepdims=True); o=g+(o-g)*.88; hi=np.clip((g-.55)/.45,0,1); o=o*(1-.13*hi); o=.045*np.float32([.85,1.0,1.18])+o*.93; o=o**.90
r=np.random.default_rng(3); gr=cv2.GaussianBlur(r.normal(size=(CH,CW,1)).astype(np.float32),(0,0),1.1)[...,None]; o=o+gr/gr.std()*.018
bl=cv2.GaussianBlur(np.clip(o-.68,0,1),(0,0),22); o=(1-(1-o)*(1-.35*bl))*255
def txt(t,px,cx,base):
    f=ImageFont.truetype('syncopate.ttf',int(px*K)); f.set_variation_by_axes([900]); b=f.getbbox(t); i=Image.new('L',(CW,CH),0); ImageDraw.Draw(i).text((cx*K-(b[0]+b[2])/2,base*K-b[3]),t,255,font=f); return np.array(i).astype(np.float32)/255
if 1:
    for m in (txt('2026',94,208,OY+618),txt('7',186,1258,OY+336)): o=o*(1-m[...,None])+np.float32([250,208,110])*m[...,None]
i=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(i); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',int(46*K)); X=70*K
for ch in 'RAAH': d.text((X,1676*K),ch,(245,245,245),font=f,anchor='lm'); X+=f.getlength(ch)+13*K
i.resize((1080,1350),Image.LANCZOS).save(D+'RAAH_2026_7_v2.png')
