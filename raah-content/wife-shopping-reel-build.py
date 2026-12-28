import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
OUT='/home/user/Testing/raah-content/RAAH_wife_shopping_reel.mp4'; W,H=1080,1920
s0=open('../knit/reel.py').read(); exec(s0[s0.index('def word'):s0.index('y,x=np.mgrid')])
rd=lambda f:cv2.cvtColor(cv2.imread(f),4)
TL=[(0,'g0'),(1.0,'g0p'),(1.2,'a0'),(1.9,'a1'),(2.9,'a2'),(3.1,'a3'),(3.9,'g1'),(4.4,'g2'),(5.0,'g2p'),(5.2,'b0'),(5.8,'b1'),(6.7,'b2'),(6.9,'b3'),(7.7,'c0'),(8.0,'c1'),(8.8,'c2'),(9.0,'p0'),(9.7,'p1'),(10.4,'p2'),(10.9,'d0'),(11.8,'d1')]
IM={k:cv2.resize(rd(f't-{k}.png'),(640,360),interpolation=cv2.INTER_AREA) for _,k in TL}
def state(t): return IM[[k for q,k in TL if t>=q-1e-6][-1]]
END=12.33; CARD=1.3
P=np.float32([[408,508],[703,483],[701,729.5],[408,692.5]])*1.5; PX=P+np.float32([[-4,-4],[4,-4],[4,5],[-4,5]]); PM=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(PM,np.int32(np.round(PX*16)),255,cv2.LINE_AA,4); PM=PM.astype(np.float32)/255; IN=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(IN,np.int32(P),1); IN=cv2.erode(IN,np.ones((15,15),np.uint8))>0
M=cv2.getPerspectiveTransform(np.float32([[0,0],[640,0],[640,360],[0,360]]),PX)
f1=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',62); T=Image.new('L',(W,H),0); d=ImageDraw.Draw(T)
for j,l in enumerate(('Gave her my card','for 5 minutes.')): d.text((540,250+j*78),l,255,font=f1,anchor='mm')
T=np.array(T).astype(np.float32)[...,None]/255; TS=cv2.GaussianBlur(T[...,0],(0,0),14)[...,None]; tag=word(30,.26); big=word(118,.24)
def room(fr,t):
    f=cv2.resize(fr,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); f=np.clip(f+.35*(f-cv2.GaussianBlur(f,(0,0),2)),0,255); r,g,b=f[...,0],f[...,1],f[...,2]
    grn=np.clip((g-np.maximum(r,b)-15)/55,0,1); occ=np.where(IN,1-grn,0); occ=cv2.morphologyEx(occ,cv2.MORPH_OPEN,np.ones((3,3))); a=PM*(1-occ)
    s=cv2.warpPerspective(state(t),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    near=cv2.dilate(PM,np.ones((15,15)))>0; f[...,1]=np.where(near,np.minimum(g,np.maximum(r,b)+4),g); f=f*(1-a[...,None])+s*.94*a[...,None]
    f=f*(1-.28*TS)*(1-T)+T*255; return over(f,tag,1770,.95)
def frame(fr,t):
    if t>=END: return over(np.full((H,W,3),14,np.float32),big,940,1)
    return room(fr,t)
if __name__=='__main__':
    cap=cv2.VideoCapture('../ref6/0.mp4'); pv=len(sys.argv)>1; N=round((END+CARD)*30); out=[]; fr=None
    if not pv: p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','../ref6/0.mp4','-map','0:v','-map','1:a','-af','apad','-t',str(N/30),'-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for n in range(N):
        ok,x=cap.read(); fr=cv2.cvtColor(x,4) if ok else fr
        if pv and n not in (10,75,100,140,205,245,295,335,362,390): continue
        f=np.clip(frame(fr,n/30),0,255).astype(np.uint8)
        if pv: out.append(cv2.resize(f,(380,676),interpolation=cv2.INTER_AREA)); n==75 and Image.fromarray(f[560:1260]).save('tv.jpg',quality=92)
        else: p.stdin.write(f.tobytes())
    if pv: Image.fromarray(np.vstack([np.hstack(out[:5]),np.hstack(out[5:])])).save('prev.jpg',quality=92)
    else: p.stdin.close(); p.wait(); print('ok',N/30)
