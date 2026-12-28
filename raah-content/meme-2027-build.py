import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from v import view
W,H=1080,1920; END=204; OUT='/home/user/Testing/raah-content/MEME_2027_free_trial.mp4'
bg=view(cv2.imread('../cat/brown_photostudio_02.jpg'),-93,-9,80,W,H).astype(np.float32); bg=cv2.GaussianBlur(np.clip(bg*1.22+6,0,250),(0,0),3.2)
SHD=np.zeros((1280,720),np.float32); cv2.ellipse(SHD,(345,893),(120,17),9,0,360,1,-1); SHD=cv2.GaussianBlur(SHD,(0,0),10)
def cam(n):      # big and centred, easing back only as the arm comes out
    u=np.clip((n-150)/16,0,1); u=u*u*(3-2*u); S=2.2+(1.80-2.2)*u; return S,1086-578*S,-128+(-42+128)*u
def key(f):
    f=f.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; d=g-np.maximum(r,b); a=1-np.clip((d-28)/75,0,1); a=cv2.erode(a,np.ones((3,3)))*.5+a*.5; c=np.dstack([b,np.minimum(g,(r+b)/2+3),r]); l=c.mean(2,keepdims=True); k=np.clip((l-62)/50,0,1); c=np.clip((l+(c-l)*(.22+.78*k))*1.08+3,0,255); return np.dstack([c*a[...,None],a*255])
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s)
def tx(L,s=82):
    k=2; f=F(s*k); i=Image.new('L',(W*k,560*k),0); t=Image.new('L',(W*k,560*k),0); d=ImageDraw.Draw(i); e=ImageDraw.Draw(t); lh=(s+38)*k; y0=(268 if len(L)>1 else 320)*k
    for j,q in enumerate(L):
        w=f.getlength(q); cy=y0+j*lh; d.rounded_rectangle([540*k-w/2-34*k,cy-lh/2-3*k,540*k+w/2+34*k,cy+lh/2+3*k],26*k,fill=255); e.text((540*k,cy-2*k),q,255,font=f,anchor='mm')
    i=np.array(i.resize((W,560),Image.LANCZOS)).astype(np.float32)/255; t=np.array(t.resize((W,560),Image.LANCZOS)).astype(np.float32)/255; m=np.zeros((H,W,1),np.float32); c=np.full((H,W,3),255,np.float32); m[:560,:,0]=i; c[:560]=255*(1-t[...,None])+14*t[...,None]
    r=Image.new('L',(W,H),0); ImageDraw.Draw(r).text((56,1850),'RAAH',165,font=F(34),anchor='lm'); r=np.array(r).astype(np.float32)[...,None]/255; return np.where(r>0,255,c),np.maximum(m,r)
TX=[(0,tx(['my 2027 free trial','just started'])),(82,tx(['one minute in and',"i'm already tired"])),(154,tx(['how do i cancel?'],92))]
cap=cv2.VideoCapture('../ref9/0.mp4'); FR=[]
while True:
    ok,f=cap.read()
    if not ok: break
    FR.append(f)
def frame(n):
    S,OX,OY=cam(n); o=cv2.warpAffine(key(FR[min(n,len(FR)-1)]),np.float32([[S,0,OX],[0,S,OY]]),(W,H),flags=cv2.INTER_CUBIC); o[...,:3]+=.6*(o[...,:3]-cv2.GaussianBlur(o[...,:3],(0,0),2.2)); o=np.clip(o,0,255); a=np.clip(o[...,3:]/255,0,1); r=bg*(1-.5*cv2.warpAffine(SHD,np.float32([[S,0,OX],[0,S,OY]]),(W,H))[...,None])*(1-a)+np.clip(o[...,:3],0,255*a); c,m=[t for q,t in TX if n>=q][-1]; return np.clip(r*(1-m)+c*m,0,255).astype(np.uint8)
if len(sys.argv)>1: cv2.imwrite('m.png',np.hstack([cv2.resize(frame(n),(480,853),interpolation=cv2.INTER_AREA) for n in (12,40,110,158,198)])); sys.exit()
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','../ref9/0.mp4','-map','0:v','-map','1:a','-t',str(END/30),'-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n in range(END): p.stdin.write(frame(n).tobytes())
p.stdin.close(); p.wait(); print('done')
