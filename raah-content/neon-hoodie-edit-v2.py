from lib import *
import sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); FB='/usr/share/fonts/opentype/inter/Inter-Black.otf'; FS='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OUT='/home/user/Testing/raah-content/RAAH_neon_hoodie_reel_v2.mp4'; A=dict(h=.86)
# beats, kind, args.  b = white hoodie, a = hood + shades (cropped above the vest logo)
D=dict(h=.62,y0=.38,z0=1.0,z1=1.06)
S=[(2,'one',('b',.05,1.0,.575,.585),dict(z0=1.07,z1=1.0)),
   (4,'hero','h1',(('b',2.05,48,1.0,.56,.585),dict(z0=1.0,z1=1.05))),
   (1,'one',('b',4.3,1.0,.64,.66),D),(1,'one',('a',2.0,1.25,.53,.56),A),(1,'one',('b',7.9,1.5,.60,.62),{}),(1,'one',('b',9.1,1.0,.59,.585),{}),
   (3,'tri',[('b',23.6,.50),('b',15.4,.50),('b',12.2,.50)],{}),
   (4,'hero','h2',(('b',9.75,48,1.0,.575,.60),dict(z0=1.0,z1=1.05))),
   (1,'one',('b',1.25,1.0,.50,.53),D),(1,'one',('b',18.3,1.2,.60,.61),{}),(1,'one',('a',11.9,1.25,.57,.54),A),(1,'one',('b',6.95,1.0,.62,.635),dict(h=.66,y0=.32,z0=1.0,z1=1.06)),
   (2,'one',('b',13.7,1.0,.70,.76),{}),(2,'one',('b',22.2,1.0,.52,.55),dict(z0=1.0,z1=1.05)),
   (4,'end',('b',4.85,1.0,.60,.605),dict(z0=1.0,z1=1.07))]
def word(t,f,px,tr,cy,fit=None):
    ft=ImageFont.truetype(f,px); w=[ft.getlength(c) for c in t]; tot=sum(w)+tr*(len(t)-1); i=Image.new('L',(int(tot)+40,int(px*1.5)),0); d=ImageDraw.Draw(i); x=20
    for c,q in zip(t,w): d.text((x,px*.1),c,255,font=ft); x+=q+tr
    i=i.crop(i.getbbox()); 
    if fit: i=i.resize((fit[0],fit[1]),Image.LANCZOS)
    a=np.zeros((H,W),np.float32); y=cy-i.height//2; X=(W-i.width)//2; a[y:y+i.height,X:X+i.width]=np.array(i)/255.; return a[...,None]
Y,X=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.42*np.clip(np.hypot((X-540)/900,(Y-900)/1250),0,1)**2.2)[...,None]
TAG=word('RAAH',FS,34,12,1770)
def grade(f,s):
    f=f.astype(np.float32)/255; l=(f@np.float32([.11,.59,.30]))[...,None]
    if s=='b': f=f*np.float32([1.02,.90,1.03]); w=np.clip((l-.42)/.30,0,1); f=l+(f-l)*(.92-.40*w); f=f*(1+.10*w)
    else: f=f*np.float32([1.0,.97,1.02]); f=l+(f-l)*.96; f=f*1.10
    f=np.clip(f,0,1.2); f=f*f*(3-2*np.clip(f,0,1))*.55+f*.45; f=np.clip((f-.018)*1.03,0,1)
    q=cv2.resize(f,(W//4,H//4) if f.shape[0]==H else (f.shape[1]//4,f.shape[0]//4),interpolation=cv2.INTER_AREA); hi=np.clip(q-.62,0,1); g=cv2.resize(cv2.GaussianBlur(hi,(0,0),9),(f.shape[1],f.shape[0])); return 1-(1-f)*(1-np.clip(g*.55,0,1))
def sharp(f): return np.clip(f.astype(np.float32)+.55*(f.astype(np.float32)-cv2.GaussianBlur(f,(0,0),1.6)),0,255)
def whip(f,k,ax):
    if k<3: return f
    q=np.zeros((k,k),np.float32); (q[k//2].fill(1/k) if ax==0 else q[:,k//2].fill(1/k)); return cv2.filter2D(f,-1,q,borderType=cv2.BORDER_REFLECT)
def finish(f,i,n,tag=True):
    f=f*VG
    if tag: f=f*(1-TAG*.8)+TAG*.8*.96
    r=np.random.default_rng(i*1000+n); g=cv2.resize(r.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H))[...,None]; return np.clip((f+g*.016)*255,0,255).astype(np.uint8)
# head track in half-size pixels: frame, centre x, centre y, radius x, radius y
HEAD={'h1':([0,10,28,47],[268,288,314,300],[228,232,226,222],[101,103,104,106],[96,98,98,100]),'h2':([0,3,19,34,47],[250,252,263,265,256],[300,300,300,283,240],[116,116,116,124,140],[104,104,108,116,140])}
def seg(a):
    i,pv=a; b,k,p,kw=S[i]; n=b*B; out=[]
    if k in('one','end'):
        s,t,sp,c0,c1=p; F=clip(s,t,n,sp,c0,c1,**kw); EN=word('RAAH',FS,120,44,960)
        for j,f in enumerate(F):
            g=grade(sharp(f),s)
            if b==1 and j<3: g=whip(g,[61,33,13][j],i%2)          # short travel into the quick shots
            if i==0: g=g*min(1,.25+j/9)
            if k=='end': u=np.clip((j-27)/11,0,1); u=u*u*(3-2*u); g=cv2.GaussianBlur(g,(0,0),.1+13*u) if u>0 else g; g=g*(1-.62*u); g=g*(1-EN*u)+EN*u*.97; q=np.clip((n-1-j)/6,0,1); g=g*q
            out.append(finish(g,i,j,k!='end'))
    elif k=='hero':
        F=clip(*kw[0],**kw[1]); M=np.load(f'mask_{p}.npy').astype(np.float32)/255; T=word('RAAH',FB,420,-14,352 if p=='h1' else 392,(1010,392))
        for j,f in enumerate(F):
            m=np.median(M[max(0,j-3):j+4],0); m=np.clip((m-.45)/.3,0,1).astype(np.float32); K=HEAD[p]; hx,hy,rx,ry=[np.interp(j,K[0],q) for q in K[1:]]; yy,xx=np.mgrid[0:960,0:540].astype(np.float32); e=np.hypot((xx-hx)/rx,(yy-hy)/ry)
            q=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA),6).astype(np.float32),(0,0),2.2); hair=np.clip((74-q)/20,0,1)*np.clip((1.07-e)/.06,0,1); lim=np.interp(j,[12,22],[.86,1.0]) if p=='h1' else .90; inn=np.clip((lim-e)/.06,0,1); band=yy<hy+ry*.75      # hair by darkness, strings bridged inside the head
            near=np.clip((1.08-e)/.05,0,1); arm=(xx<hx-rx*.9)*(p=='h1'); m=np.where(band,np.maximum(np.maximum(m*np.maximum(near,arm),hair),inn),m).astype(np.float32); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); EL=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)); m=np.where(band,cv2.morphologyEx(m,cv2.MORPH_OPEN,EL),m).astype(np.float32); m=cv2.GaussianBlur(cv2.resize(m,(W,H)),(0,0),2.0)[...,None]
            g=grade(sharp(f),'b'); u=min(1,(j+1)/7); u=1-(1-u)**3; sc=1.16-.16*u+.03*j/47; t=cv2.warpAffine(T[...,0],np.float32([[sc,0,540*(1-sc)],[0,sc,372*(1-sc)]]),(W,H))[...,None]*u
            lum=g@np.float32([.11,.59,.30]); strings=np.clip((lum-.70)/.22,0,1)[...,None]*.55                 # brightest neon threads stay in front of the letters
            t=t*(1-m)*(1-strings); gl=cv2.resize(cv2.GaussianBlur(cv2.resize(t,(W//4,H//4)),(0,0),8),(W,H))[...,None]*(1-m); g=g*(1-.96*t)+np.float32([1.0,.97,.98])*.96*t+gl*np.float32([.30,.12,.16])*.6; out.append(finish(np.clip(g,0,1),i,j,False))
    else:
        hh=(H-2*10)//3; R=[clip(s,t,n,1.0,c-.012,c+.012,h=.90,y0=.08,z0=1.0,z1=1.05,size=(W,hh)) for s,t,c in p]
        for j in range(n):
            g=np.zeros((H,W,3),np.float32)
            for q in range(3):
                u=np.clip((j-q*6+1)/6,0,1); u=1-(1-u)**3
                if u<=0: continue
                v=grade(sharp(R[q][j]),p[q][0]); dx=int((1-u)*W)*(1 if q%2 else -1); v=whip(v,int(70*(1-u))|1,0) if u<1 else v; g[q*(hh+10):q*(hh+10)+hh]=cv2.warpAffine(v,np.float32([[1,0,dx],[0,1,0]]),(W,hh))
            out.append(finish(g,i,j,False))
    if pv: return cv2.resize(out[{'end':n-10,'tri':n-2}.get(k,int(n*.6))],(270,480),interpolation=cv2.INTER_AREA)
    pr=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'seg/{i:02d}.mp4'],stdin=subprocess.PIPE)
    for f in out: pr.stdin.write(f.tobytes())
    pr.stdin.close(); pr.wait(); return n
if __name__=='__main__':
    pv=len(sys.argv)>1; ids=sorted(range(len(S)),key=lambda i:-S[i][0])
    with ProcessPoolExecutor(4) as ex: R=dict(zip(ids,ex.map(seg,[(i,pv) for i in ids])))
    if pv: L=[R[i] for i in range(len(S))]; L+=[np.zeros_like(L[0])]*(-len(L)%8); cv2.imwrite('ed2.png',np.vstack([np.hstack(L[k:k+8]) for k in range(0,len(L),8)])); sys.exit()
    open('l.txt','w').write(''.join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(S))))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','l.txt','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-map','0:v','-map','1:a','-shortest','-c:v','libx264','-crf','17','-maxrate','18M','-bufsize','36M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',OUT],check=True); print('frames',sum(R.values()))
