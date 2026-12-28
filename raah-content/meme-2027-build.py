import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from v import view
W,H=1080,1920; END=204; OUT='/home/user/Testing/raah-content/MEME_2027_haath_pakar_le.mp4'
bg=view(cv2.imread('../cat/brown_photostudio_02.jpg'),-93,-9,80,W,H).astype(np.float32); bg=cv2.GaussianBlur(np.clip(bg*1.22+6,0,250),(0,0),3.2)
S,OX,OY=1.70,97,62; y,x=np.mgrid[0:H,0:W].astype(np.float32); sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(690,1600),(280,38),6,0,360,1,-1); bg*=1-.5*cv2.GaussianBlur(sh,(0,0),22)[...,None]
def key(f):
    f=f.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; d=g-np.maximum(r,b); a=1-np.clip((d-28)/75,0,1); a=cv2.erode(a,np.ones((3,3)))*.5+a*.5; c=np.dstack([b,np.minimum(g,(r+b)/2+3),r]); l=c.mean(2,keepdims=True); k=np.clip((l-62)/50,0,1); c=np.clip((l+(c-l)*(.22+.78*k))*1.08+3,0,255); return np.dstack([c*a[...,None],a*255])
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',s)
def tx(L,s=96):
    i=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(i)
    for j,t in enumerate(L): d.text((540,262+j*(s+16)),t,(255,255,255,255),font=F(s),anchor='mm',stroke_width=9,stroke_fill=(0,0,0,255))
    d.text((60,1838),'RAAH',(255,255,255,150),font=F(34),anchor='lm'); a=np.array(i).astype(np.float32); return a[...,2::-1],a[...,3:]/255
TX=[(0,tx(['2026 khatam','ho gaya!'],106)),(82,tx(['Phir 2026 ke','goals yaad aaye.'],98)),(154,tx(['2027 bhai,','haath pakar le.'],106))]
cap=cv2.VideoCapture('../ref9/0.mp4'); FR=[]
while True:
    ok,f=cap.read()
    if not ok: break
    FR.append(f)
def frame(n):
    o=cv2.warpAffine(key(FR[min(n,len(FR)-1)]),np.float32([[S,0,OX],[0,S,OY]]),(W,H),flags=cv2.INTER_CUBIC); a=np.clip(o[...,3:]/255,0,1); r=bg*(1-a)+np.clip(o[...,:3],0,255*a); c,m=[t for q,t in TX if n>=q][-1]; return np.clip(r*(1-m)+c*m,0,255).astype(np.uint8)
if len(sys.argv)>1: cv2.imwrite('m.png',np.hstack([cv2.resize(frame(n),(480,853),interpolation=cv2.INTER_AREA) for n in (12,40,110,195)])); sys.exit()
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','../ref9/0.mp4','-map','0:v','-map','1:a','-t',str(END/30),'-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n in range(END): p.stdin.write(frame(n).tobytes())
p.stdin.close(); p.wait(); print('done')
