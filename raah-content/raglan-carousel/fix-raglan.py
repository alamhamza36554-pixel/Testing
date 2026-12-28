import cv2,numpy as np
from PIL import Image
im=np.array(Image.open('/home/user/Testing/raah-content/raglan-carousel/cover-photo.png').convert('RGB')).astype(np.float32); K=1920/1659; H,W=im.shape[:2]
def bz(p,n=60): p=np.array(p,float); t=np.linspace(0,1,n)[:,None]; return (1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3]
Rs=bz([(908,884),(985,935),(1085,1040),(1152,1205)]); Ls=bz([(722,822),(620,835),(440,880),(318,985)])
def mask(P): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(P)*K*16)],255,cv2.LINE_AA,4); return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.0)
R=mask(list(Rs)+[(1200,1190),(1200,1050),(1090,860),(960,845),(905,850)]); L=mask(list(Ls)+[(290,960),(280,830),(380,770),(500,790),(600,745),(665,750),(735,800)])
lum=im.mean(2); mx=im.max(2)-im.min(2); hsv=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_RGB2HSV); bg=(lum>232)&(mx<14); bg=cv2.morphologyEx(bg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); bgs=cv2.GaussianBlur(cv2.dilate(bg,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1)
navy0=((im[...,2]>im[...,0]+10)&(lum<135)); stone=np.clip((lum-120)/40,0,1)
wb=np.clip(R+L,0,1)*(1-bgs); pale=np.clip((lum-62)/22,0,1); w=wb*pale
low=cv2.GaussianBlur(lum,(0,0),9); fold=np.clip(low/212.,.45,1.08)**2.3; r=np.random.default_rng(2); nz=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),1.5); nz=nz/nz.std()*4.2; det=np.clip(lum-cv2.GaussianBlur(lum,(0,0),4),-16,16)*.55
S=np.float32([44,54,69]); dye=S*fold[...,None]+(det+nz)[...,None]*np.float32([.9,1,1.12])
# pull every blue tone to the slate navy of the real garment
b=np.clip((im[...,2]-im[...,0]-6)/22,0,1)*np.clip((190-lum)/40,0,1); y,x=np.mgrid[0:H,0:W]; b*=(~((x>820*K)&(x<1010*K)&(y>480*K)&(y<700*K))).astype(np.float32); b=cv2.GaussianBlur(b,(0,0),1.2); g=lum[...,None]; tint=g*1.13*np.float32([.80,.965,1.205])+3; o=im*(1-b[...,None])+tint*b[...,None]
o=o*(1-w[...,None])+dye*w[...,None]
o0=o.copy(); edge=cv2.GaussianBlur(np.abs(cv2.Sobel(cv2.GaussianBlur(np.clip((lum-120)/40,0,1),(0,0),2),5,1,0))+np.abs(cv2.Sobel(cv2.GaussianBlur(np.clip((lum-120)/40,0,1),(0,0),2),5,0,1)),(0,0),7); edge=np.clip(edge*3.2,0,1)*cv2.GaussianBlur(cv2.erode((wb>.5).astype(np.float32),np.ones((5,5)))+0,(0,0),6).clip(0,1)
dark=((o.mean(2)<118)&(bgs<.05)).astype(np.float32); num=cv2.GaussianBlur(o*dark[...,None],(0,0),17); den=cv2.GaussianBlur(dark,(0,0),17)[...,None]+1e-3; sm=num/den+(nz)[...,None]*np.float32([.9,1,1.12]); o=o*(1-edge[...,None])+sm*edge[...,None]
for c in (Rs,Ls):
    s=np.zeros((H,W),np.uint8); cv2.polylines(s,[np.int32(c*K*16)],False,255,4,cv2.LINE_AA,4); s=cv2.GaussianBlur(s.astype(np.float32)/255,(0,0),1.0)*(1-bgs); o=o*(1-.72*s[...,None])+np.float32([24,28,38])*.72*s[...,None]; sd=cv2.GaussianBlur(np.roll(s,(5,-3),(0,1)),(0,0),4)*.5; o*=(1-.35*sd)[...,None]
# stray green fleck under the nose
m=np.zeros((H,W),np.uint8); cv2.circle(m,(int(803*K),int(586*K)),13,255,-1); q=cv2.inpaint(np.clip(o,0,255).astype(np.uint8),m,7,cv2.INPAINT_TELEA); a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),3)[...,None]; o=o*(1-a)+q*a
o=np.clip(o,0,255).astype(np.uint8); Image.fromarray(o).save('cover-fixed.png'); Image.fromarray(np.hstack([im.astype(np.uint8)[500:1500,200:1500],o[500:1500,200:1500]])).resize((1820,700)).save('cmp.png')
