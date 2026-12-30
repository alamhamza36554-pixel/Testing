import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
k=2; W,H=1080*k,1350*k; y,x=np.mgrid[0:H,0:W].astype(np.float32)
o=np.float32([250,249,246])*(1.0-.13*np.clip(np.hypot((x-W/2)/(W*.75),(y-H*.38)/(H*.75)),0,1.2)**2)[...,None]; o=np.clip(o,0,255)
MF='/usr/share/fonts/opentype/montserrat/Montserrat-Black.otf'
def text(t,w,cy,col,sx=1.0,blur=0):
    global o
    f=ImageFont.truetype(MF,400); b=f.getbbox(t); i=Image.new('L',(b[2]-b[0],b[3]-b[1]),0); ImageDraw.Draw(i).text((-b[0],-b[1]),t,255,font=f); h=int(i.height*w*k/i.width*sx); i=i.resize((int(w*k),h),Image.LANCZOS); m=np.zeros((H,W),np.float32); X=(W-i.width)//2; Y=int(cy*k-h/2); m[Y:Y+h,X:X+i.width]=np.array(i)/255.; o=o*(1-m[...,None])+np.float32(col)*m[...,None]
rg=np.random.default_rng(27); COL=[(214,170,78),(232,198,120),(186,188,192),(232,233,236),(224,184,98)]
def confetti(n,lo,hi,s0,s1,blur,avoid=None):
    global o
    L=np.zeros((H,W,4),np.float32)
    for _ in range(n):
        cx,cy=rg.uniform(0,W),rg.uniform(lo*k,hi*k)
        if avoid is not None and avoid[int(min(cy,H-1)),int(min(cx,W-1))]: continue
        w=rg.uniform(s0,s1)*k; h=w*rg.uniform(.28,1.0); c=np.float32(COL[rg.integers(len(COL))])*rg.uniform(.82,1.1); p=cv2.boxPoints(((cx,cy),(w,h),rg.uniform(0,180))); cv2.fillPoly(L,[np.int32(p*8)],(*[float(v) for v in np.clip(c,0,255)],255.),cv2.LINE_AA,3)
    a=L[...,3:]/255; pm=L[...,:3]*a
    sh=cv2.GaussianBlur(cv2.warpAffine(a[...,0],np.float32([[1,0,4*k],[0,1,7*k]]),(W,H)),(0,0),4*k)[...,None]; o=o*(1-.16*sh)
    if blur: a=cv2.GaussianBlur(a[...,0],(0,0),blur*k)[...,None]; pm=cv2.GaussianBlur(pm,(0,0),blur*k)
    o=o*(1-a)+pm
TOT=np.zeros((H,W),np.float32); FACE=np.zeros((H,W),bool)
def man(n,face,fw,cx,top,ytop,back):
    global o,TOT
    c=cv2.imread(f'raah-{n}_cut.png',-1).astype(np.float32); c=c[...,[2,1,0,3]]; s=face*k/fw; a=c[...,3]/255; col=np.where(a.sum(0)>20)[0]; mid=(col[0]+col[-1])/2; c[...,:3]=np.clip(c[...,:3]*1.05+3,0,255); c[...,:3]*=a[...,None]
    M=np.float32([[s,0,cx*k-mid*s],[0,s,ytop*k-top*s]]); q=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); A=np.clip(q[...,3:]/255,0,1)
    sh=cv2.GaussianBlur(cv2.warpAffine(A[...,0],np.float32([[1,0,0],[0,1,10*k]]),(W,H)),(0,0),16*k)[...,None]; o=o*(1-(.30 if TOT.any() else .16)*sh); o=o*(1-A)+np.clip(q[...,:3],0,255*A); TOT=np.maximum(TOT,A[...,0]); FACE[int((ytop-10)*k):int((ytop+face*1.75)*k),int((cx-face*.85)*k):int((cx+face*.85)*k)]=1
text('HAPPY NEW YEAR',960,98,(18,18,18)); text('2027',1000,330,(18,18,18),1.02); confetti(120,0,860,9,19,0)
man('green-acid-wash-hoodie',114,204,356,36,424,1); man('brown-acid-wash-hoodie',112,186,724,64,432,1)
man('glossy-faux-leather-jacket',126,214,186,73,560,0); man('stone-raglan-sweatshirt',122,204,894,65,560,0); man('off-white-cable-knit-sweater',130,221,540,76,588,0)
text('RAAH',150,1296,(255,255,255)) if 0 else None
BD=cv2.dilate((TOT>.1).astype(np.uint8),np.ones((40*k,40*k),np.uint8))>0; confetti(26,440,800,14,24,.0,BD); confetti(9,20,620,28,40,4.5,BD)
i=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(i); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',42*k); g=14*k; X=W/2-(sum(f.getlength(c) for c in 'RAAH')+3*g)/2
for c in 'RAAH': d.text((X,1300*k),c,(255,255,255),font=f,anchor='lm'); X+=f.getlength(c)+g
i.resize((1080,1350),Image.LANCZOS).save('post.png')
