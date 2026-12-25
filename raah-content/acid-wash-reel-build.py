import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw
W,H=1080,1920; FPS=30; rng=np.random.default_rng(7)
REF='/tmp/claude-0/s/200256149982/scratchpad/ref5/0.mp4'; OUT='/home/user/Testing/raah-content/RAAH_acid_wash_reel_v1.mp4'
# --- raah wordmark redrawn from the brand's own posts
def logo(w):
    k=4*w/560; im=Image.new('L',(4*w,int(210*k)),0); d=ImageDraw.Draw(im); X=lambda x:(x-219)*k; Y=lambda y:(y-131)*k
    R=lambda a,b,c,e,f=255:d.rectangle([X(a),Y(b),X(c),Y(e)],fill=f); E=lambda cx,cy,r,f=255:d.ellipse([X(cx-r),Y(cy-r),X(cx+r),Y(cy+r)],fill=f)
    E(303,256,76); E(303,256,40,0); R(258,216,400,340,0); R(290,131,400,340,0); R(220,185,258,331)
    for cx,s in ((373,415),(546,588)): E(cx,258,79); E(cx,258,43,0); R(s,185,s+36,331)
    E(711,247,67); E(711,247,30,0); R(676,247,746,340,0); R(741,247,778,331); R(645,133,683,331)
    return np.array(im.resize((w,int(210*w/560)),Image.LANCZOS)).astype(np.float32)/255
# --- concrete floor
def concrete(seed,base):
    r=np.random.default_rng(seed); n=np.zeros((H,W),np.float32)
    for s,a in ((4,1.3),(9,.8),(26,.45),(80,.32),(260,.22),(600,.15)):
        g=r.normal(size=(s*16//9+2,s+2)).astype(np.float32); n+=a*cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)
    st=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),sigmaX=26,sigmaY=2); st=cv2.warpAffine(st,cv2.getRotationMatrix2D((W/2,H/2),24,1.6),(W,H)); n+=.10*st/st.std()
    fine=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),.9); n=n/n.std()*7+fine/fine.std()*2.2
    pit=np.zeros((H,W),np.float32)
    for _ in range(260): cv2.circle(pit,(int(r.integers(W)),int(r.integers(H))),int(r.integers(1,3)),float(r.uniform(-1,1)),-1)
    n+=cv2.GaussianBlur(pit,(0,0),.8)*26
    y,x=np.mgrid[0:H,0:W]; light=1.18-.42*((W-x)/W*.55+y/H*.45)
    return np.clip((base+n)[...,None]*light[...,None]*np.array([1.0,.99,.95],np.float32),0,255).astype(np.float32)
def shot(c,scale,rot,foc,dst,fl):
    src=cv2.cvtColor(cv2.imread(f'{c}-cut.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32); a=src[...,3:]/255; pm=np.dstack([src[...,:3]*a,a])
    M=cv2.getRotationMatrix2D(foc,rot,scale); M[:,2]+=np.array(dst)-np.array(foc)
    o=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_CUBIC if scale>1 else cv2.INTER_AREA); al=np.clip(o[...,3:],0,1); rgb=np.clip(o[...,:3],0,255)
    if scale>1.2: rgb=np.clip(rgb+.9*(rgb-cv2.GaussianBlur(rgb,(0,0),2.2)),0,255)
    bg=concrete(*fl); s=al[...,0]
    for dx,dy,b,k in ((-6,10,7,.65),(-28,36,26,.6),(-70,80,75,.45)):
        sh=cv2.GaussianBlur(cv2.warpAffine(s,np.float32([[1,0,dx],[0,1,dy]]),(W,H)),(0,0),b); bg=bg*(1-k*sh[...,None])
    y,x=np.mgrid[0:H,0:W]; light=(1.16-.40*((W-x)/W*.6+y/H*.4))[...,None]
    edge=np.clip(cv2.GaussianBlur(s,(0,0),22),0,1)[...,None]; rim=.72+.28*np.clip((edge-.5)*2.2,0,1)   # edges roll away from the light
    g=np.clip((rgb*light*rim/255),0,1); g=np.clip((g-.5)*1.10+.5,0,1)*255
    return bg*(1-al*1)+g*al if True else None
# --- neon icon, traced on the same hoodie
k=np.load('green-k.npy').astype(np.float32); p=cv2.approxPolyDP(k.reshape(-1,1,2),2.5,True)[:,0]
L=[np.vstack([p,p[:1]])]+[np.array(q,np.float32) for q in (
 [(355,150),(385,195),(450,255),(543,335),(620,270),(700,195),(733,150)],[(300,302),(400,330),(500,350),(523,357),(543,335)],[(787,302),(690,328),(590,350),(523,357)],
 [(400,192),(688,192)],[(405,325),(450,352),(523,368),(610,366),(690,330)],
 [(157,540),(210,575),(264,608)],[(928,540),(870,580),(817,612)],[(264,410),(268,500),(262,680),(245,900),(232,1060),(240,1150)],[(812,410),(810,560),(822,760),(842,950),(850,1060),(842,1155)],
 [(360,826),(718,826),(795,1040),(765,1140)],[(360,826),(278,1040),(305,1140)],[(240,1150),(400,1142),(540,1140),(700,1142),(842,1155)],
 [(82,1212),(150,1205),(232,1212)],[(850,1212),(920,1205),(1003,1212)])]
SC=.98; FOC=(543,716); DST=(540,930)
T=lambda q:(q-np.array(FOC))*SC+np.array(DST)
def dash(q):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; t=np.arange(0,s[-1],4); return np.stack([np.interp(t,s,q[:,0]),np.interp(t,s,q[:,1])],1)
LL=[dash(T(q)) for q in L]
pt=[]  # acid-wash flecks inside the outline
ins=cv2.warpAffine(np.array(Image.open('green-cut.png'))[...,3],np.float32([[SC,0,DST[0]-FOC[0]*SC],[0,SC,DST[1]-FOC[1]*SC]]),(W,H)); ins=cv2.erode(ins,np.ones((45,45),np.uint8))
for _ in range(900):
    x,y=rng.integers(W),rng.integers(H)
    if ins[y,x]>200 and len(pt)<0:
        an=np.cumsum(np.r_[rng.uniform(0,6.28),rng.normal(0,.9,5)]); pt.append(np.c_[x+np.cumsum(np.cos(an)*9),y+np.cumsum(np.sin(an)*9)])
def neon(pr,glow,fl=1.0):
    m=np.zeros((H,W),np.uint8)
    for i,q in enumerate(LL):
        e=np.clip(pr*1.7-(0 if i==0 else .55+.02*i),0,1)*1.0
        n=int(len(q)*min(e/(1 if i==0 else .35),1))
        if n>1: cv2.polylines(m,[np.round(q[:n]*8).astype(np.int32)],False,255,9 if i==0 else 6,cv2.LINE_AA,3)
    f=int(len(pt)*np.clip((pr-.75)*4,0,1))
    for q in pt[:f]: cv2.polylines(m,[np.round(q*8).astype(np.int32)],False,190,3,cv2.LINE_AA,3)
    m=m.astype(np.float32)/255; sm=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA)
    g=cv2.resize(cv2.GaussianBlur(sm,(0,0),3),(W,H))*1.1+cv2.resize(cv2.GaussianBlur(sm,(0,0),13),(W,H))*1.5
    o=m[...,None]*np.array([255,246,250])+g[...,None]*np.array([120,235,175])*glow
    return np.clip(o*fl,0,255).astype(np.float32)
A=('green',SC,0,FOC,DST)
CUT=[0,3.30,3.7333,4.2667,4.8667,5.40,5.90,6.4667,7.00,7.5667]
S=[A+((11,74),),('green',1.75,24,(543,300),(500,700),(12,72)),('green',.93,-17,FOC,(545,960),(13,76)),('green',1.72,32,(560,1010),(560,1000),(14,72)),
   ('brown',SC,0,(541,721),DST,(15,66)),('brown',1.75,-24,(543,300),(580,700),(16,64)),('brown',.93,17,(541,721),(535,960),(17,68)),('brown',1.72,-32,(520,1010),(520,1000),(18,64))]
lg=logo(170); wm=np.zeros((H,W,1),np.float32); y0=1560; wm[y0:y0+lg.shape[0],455:625,0]=lg
st=[shot(*q) for q in S]; st=[q*(1-.85*wm)+245*.85*wm for q in st]
gc=cv2.cvtColor(cv2.imread('green-cut.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32); a=gc[...,3:]/255
hb=cv2.warpAffine(np.dstack([gc[...,:3]*a]),np.float32([[SC,0,DST[0]-FOC[0]*SC],[0,SC,DST[1]-FOC[1]*SC]]),(W,H),flags=cv2.INTER_AREA)
if len(sys.argv)>1:
    fr=[neon(.45,1),neon(1,1),neon(1,1.6)*.6+hb*.7]+st; o=np.zeros((2*640,6*360,3),np.uint8)
    for i,f in enumerate(fr[:12]): o[(i//6)*640:(i//6)*640+640,(i%6)*360:(i%6)*360+360]=cv2.resize(np.clip(f,0,255).astype(np.uint8),(360,640),interpolation=cv2.INTER_AREA)
    Image.fromarray(o).save('prev.jpg',quality=92); sys.exit()
ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',REF,'-map','0:v','-map','1:a','-c:v','libx264','-crf','16','-maxrate','14M','-bufsize','28M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
gr=[rng.normal(0,2.2,(H,W,1)).astype(np.float32) for _ in range(5)]
N=round(CUT[-1]*FPS); full=None
for n in range(N):
    t=n/FPS
    if t<CUT[1]-1e-3:
        if t<1.95: f=neon(min(t/1.75,1)**.9,.8)
        elif t<2.73:
            if full is None: full=[neon(1,g) for g in (.8,1.0,1.25)]
            f=full[int((t-1.95)*FPS)%3 if 2.13<t<2.3 else (2 if t>2.55 else 1)]
        else:   # neon burns off and the real hoodie is left in the same place
            u=(t-2.73)/.57; f=full[2]*max(0,1.5*(1-u*1.6))+hb*min(1,u*1.7)
    else: f=st[max(i for i in range(1,9) if t>=CUT[i]-1e-3)-1]
    ff.stdin.write(np.clip(f+gr[n%5],0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print('done',N)
