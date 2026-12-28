import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
OUT='/home/user/Testing/raah-content/RAAH_browser_history_reel.mp4'; W,H=1080,1920
s0=open('../knit/reel.py').read(); exec(s0[s0.index('def word'):s0.index('y,x=np.mgrid')])
rd=lambda f:cv2.cvtColor(cv2.imread(f),4)
ht,hv,bt,bv,ct,cv=map(rd,('h_tv.png','h_v.png','hb_tv.png','hb_v.png','c_tv.png','c_v.png')); QT=[rd(f'qt{i:02d}.png') for i in range(31)] if False else None
import glob; QT=[rd(f) for f in sorted(glob.glob('qt*.png'))]; QV=[rd(f) for f in sorted(glob.glob('qv*.png'))]
def scroll(p,bar,h,y): y=int(np.clip(y,0,p.shape[0]-(h-bar.shape[0]))); return np.vstack([bar,p[y:y+h-bar.shape[0]]])
def ease(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def state(t,v):       # what the TV shows at time t
    if t<4.4: y=sum(ease((t-a)/.35) for a in (.9,1.7,2.35,2.9,3.5)); return scroll(hv,bv,1920,y*300) if v else scroll(ht,bt,1080,y*282)
    if t<7.4: return cv if v else ct
    i=int(np.clip((t-7.7)*15,0,len(QT)-1)); return (QV if v else QT)[i]
INS=[(2.2,3.9),(5.4,6.9),(8.6,10.5)]; END=12.33; CARD=1.3
P=np.float32([[408,508],[703,483],[701,729.5],[408,692.5]])*1.5; M=cv2.getPerspectiveTransform(np.float32([[0,0],[640,0],[640,360],[0,360]]),P+np.float32([[-1,-1],[1,-1],[1,1],[-1,1]]))
f1=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',62); T=Image.new('L',(W,H),0); d=ImageDraw.Draw(T)
for j,l in enumerate(('She checked his','browser history.')): d.text((540,250+j*78),l,255,font=f1,anchor='mm')
T=np.array(T).astype(np.float32)[...,None]/255; TS=cv2.GaussianBlur(T[...,0],(0,0),14)[...,None]; tag=word(30,.26); big=word(118,.24)
def room(fr,t):
    f=cv2.resize(fr,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); f=np.clip(f+.35*(f-cv2.GaussianBlur(f,(0,0),2)),0,255); r,g,b=f[...,0],f[...,1],f[...,2]
    z=np.zeros((H,W),np.float32); cv2.fillConvexPoly(z,np.int32(cv2.convexHull(P)[:,0]),1.0); z=cv2.dilate(z,np.ones((9,9))); a=np.clip((g-np.maximum(r,b)-25)/70,0,1)*z; a=cv2.GaussianBlur(a,(0,0),.8)
    s=cv2.warpPerspective(cv2.resize(state(t,0),(640,360),interpolation=cv2.INTER_AREA),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    f[...,1]=np.where(z>0,np.minimum(g,np.maximum(r,b)+8),g); f=f*(1-a[...,None])+s*.93*a[...,None]
    f=f*(1-.28*TS)*(1-T)+T*255; return over(f,tag,1770,.95)
def frame(fr,t):
    if t>=END: return over(np.full((H,W,3),14,np.float32),big,940,1)
    if any(a<=t<b for a,b in INS): return state(t,1).astype(np.float32)
    return room(fr,t)
if __name__=='__main__':
    cap=cv2.VideoCapture('../ref6/0.mp4'); pv=len(sys.argv)>1; N=round((END+CARD)*30); out=[]; fr=None
    if not pv: p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','../ref6/0.mp4','-map','0:v','-map','1:a','-af','apad','-t',str(N/30),'-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for n in range(N):
        ok,x=cap.read(); fr=cv2.cvtColor(x,4) if ok else fr
        if pv and n not in (15,75,130,150,180,235,275,310,345,390): continue
        f=np.clip(frame(fr,n/30),0,255).astype(np.uint8)
        if pv: out.append(cv2.resize(f,(380,676),interpolation=cv2.INTER_AREA)); n==130 and Image.fromarray(f[560:1260]).save('tv.jpg',quality=92)
        else: p.stdin.write(f.tobytes())
    if pv: Image.fromarray(np.vstack([np.hstack(out[:5]),np.hstack(out[5:])])).save('prev.jpg',quality=92)
    else: p.stdin.close(); p.wait(); print('ok',N/30)
