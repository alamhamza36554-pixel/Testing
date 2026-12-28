import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from v import view
W,H=1080,1920; END=204; OUT='/home/user/Testing/raah-content/MEME_2027_my_year.mp4'
bg=view(cv2.imread('../cat/brown_photostudio_02.jpg'),-93,-9,80,W,H).astype(np.float32); bg=cv2.GaussianBlur(np.clip(bg*1.22+6,0,250),(0,0),3.2)
SHD=np.zeros((1280,720),np.float32); cv2.ellipse(SHD,(345,893),(120,17),9,0,360,1,-1); SHD=cv2.GaussianBlur(SHD,(0,0),10)
def cam(n):      # big and centred, easing back only as the arm comes out
    u=np.clip((n-150)/16,0,1); u=u*u*(3-2*u); S=2.2+(1.80-2.2)*u; return S,1086-578*S,-128+(-42+128)*u
def key(f):
    f=f.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; d=g-np.maximum(r,b); a=1-np.clip((d-28)/75,0,1); a=cv2.erode(a,np.ones((3,3)))*.5+a*.5; c=np.dstack([b,np.minimum(g,(r+b)/2+3),r]); l=c.mean(2,keepdims=True); k=np.clip((l-62)/50,0,1); c=np.clip((l+(c-l)*(.22+.78*k))*1.08+3,0,255); return np.dstack([c*a[...,None],a*255])
from PIL import ImageFilter
MF='/usr/share/fonts/opentype/montserrat/Montserrat-Black.otf'; YL=(255,222,40,255); WT=(255,255,255,255)
# phase start, [(line text pieces: word, start frame, colour)], size
PH=[(0,[[('2027 is',-6,WT)],[('MY YEAR!',6,YL)]],128),
    (82,[[('i said that in',82,WT)],[('2024,',97,YL),('2025,',111,YL),('2026',125,YL)]],108),
    (154,[[('give it.',154,WT)],[("it's",176,WT),('MY TURN.',180,YL)]],122)]
def sprite(t,sz,c):
    f=ImageFont.truetype(MF,sz); w=int(f.getlength(t))+90; h=int(sz*1.7); i=Image.new('RGBA',(w,h),(0,0,0,0)); g=i.copy(); ImageDraw.Draw(g).text((45,h/2+7),t,(0,0,0,235),font=f,anchor='ls' if 0 else 'lm',stroke_width=12,stroke_fill=(0,0,0,235)); i.alpha_composite(g.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(i).text((45,h/2),t,c,font=f,anchor='lm',stroke_width=8,stroke_fill=(0,0,0,255)); return i
W_=[]
for st,L,sz in PH:
    f=ImageFont.truetype(MF,sz); sp=f.getlength(' ')*1.05
    for j,l in enumerate(L):
        ws=[f.getlength(t) for t,_,_ in l]; X=540-(sum(ws)+sp*(len(l)-1))/2; y=248+j*int(sz*1.10)
        for (t,q,c),v in zip(l,ws): W_.append((st,q,X+v/2,y,sprite(t,sz,c))); X+=v+sp
_c={}
def text(n):
    st=[p[0] for p in PH if n>=p[0]][-1]; act=[(k,min(6,n-q)) for k,(s0,q,_,_,_) in enumerate(W_) if s0==st and n>=q]; ky=tuple(act)
    if ky not in _c:
        l=Image.new('RGBA',(W,H),(0,0,0,0))
        for k,e in act:
            z=[.55,.9,1.14,1.10,1.03,1.0,1.0][e]; i=W_[k][4]; r=i.resize((int(i.width*z),int(i.height*z)),Image.LANCZOS) if z!=1 else i; l.alpha_composite(r,(max(0,int(W_[k][2]-r.width/2)),int(W_[k][3]-r.height/2)))
        ImageDraw.Draw(l).text((56,1850),'RAAH',(255,255,255,165),font=ImageFont.truetype(MF,32),anchor='lm'); a=np.array(l).astype(np.float32); _c.clear(); _c[ky]=(a[...,2::-1],a[...,3:]/255)
    return _c[ky]
cap=cv2.VideoCapture('../ref9/0.mp4'); FR=[]
while True:
    ok,f=cap.read()
    if not ok: break
    FR.append(f)
def frame(n):
    S,OX,OY=cam(n); o=cv2.warpAffine(key(FR[min(n,len(FR)-1)]),np.float32([[S,0,OX],[0,S,OY]]),(W,H),flags=cv2.INTER_CUBIC); o[...,:3]+=.6*(o[...,:3]-cv2.GaussianBlur(o[...,:3],(0,0),2.2)); o=np.clip(o,0,255); a=np.clip(o[...,3:]/255,0,1); r=bg*(1-.5*cv2.warpAffine(SHD,np.float32([[S,0,OX],[0,S,OY]]),(W,H))[...,None])*(1-a)+np.clip(o[...,:3],0,255*a); c,m=text(n); return np.clip(r*(1-m)+c*m,0,255).astype(np.uint8)
if len(sys.argv)>1: cv2.imwrite('m.png',np.hstack([cv2.resize(frame(n),(480,853),interpolation=cv2.INTER_AREA) for n in (14,40,104,132,170,196)])); sys.exit()
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','../ref9/0.mp4','-map','0:v','-map','1:a','-t',str(END/30),'-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n in range(END): p.stdin.write(frame(n).tobytes())
p.stdin.close(); p.wait(); print('done')
