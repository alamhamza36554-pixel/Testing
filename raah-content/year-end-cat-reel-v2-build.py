import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from v import view
W,H=1080,1920; END=204; OUT='/home/user/Testing/raah-content/RAAH_year_end_cat_reel_v2.mp4'; SH=110
f0=H/2/np.tan(np.radians(44)); T=H+2*SH; R=view(cv2.imread('../cat/brown_photostudio_02.jpg'),56,-9,np.degrees(2*np.arctan(T/2/f0)),W,T).astype(np.float32)[2*SH:]
y,x=np.mgrid[0:H,0:W].astype(np.float32); L=R.mean(2)
Q=[[(35,-60),(680,-60),(684,142),(42,192)],[(752,-60),(1090,-60),(1090,107),(752,132)],[(62,262),(298,244),(326,1024),(116,1018)],[(388,236),(650,216),(636,1034),(404,1026)],[(752,182),(1090,165),(1090,1062),(726,1052)]]
G=np.zeros((H,W),np.uint8)
for q in Q: cv2.fillPoly(G,[np.int32([(a,b-SH) for a,b in q])],1)
G=cv2.GaussianBlur(G.astype(np.float32),(0,0),1)[...,None]
tr=np.clip((cv2.GaussianBlur(L,(0,0),1)-95)/125,0,1)[...,None]**1.4
sky=(np.float32([74,38,24])*(1-(y/1000).clip(0,1))[...,None]+np.float32([92,58,62])*(y/1000).clip(0,1)[...,None])*(.18+.82*tr)
warm=np.float32([.60,.80,1.0]); lamp=.50+.62*np.exp(-((x-760)/520)**2-((y-1330)/470)**2)+.22*np.exp(-((x-230)/360)**2-((y-1215)/230)**2); top=.42+.20*np.exp(-((y-330)/260)**2)
k=np.clip((y-880)/160,0,1); inr=R*warm*((top*(1-k)+lamp*k)[...,None])*1.0
BASE=inr*(1-G)+sky*G
# clothes rail, bulbs, neon
RY=392; sb=cv2.GaussianBlur(((np.abs(y-RY-20)<7)).astype(np.float32),(0,0),8)[...,None]; BASE*=1-.4*sb; m=np.abs(y-RY)<=6; BASE[m]=(np.interp(y[m],[RY-6,RY-3,RY+6],[70,150,30])[:,None]*np.float32([.8,.92,1.0]))
bulbs=[(int(a),int(352+30*np.sin(np.pi*((a%360)/360)))) for a in range(20,1080,86)]; wire=np.array([(a,340+30*np.sin(np.pi*((a%360)/360))) for a in range(0,1081,6)],np.int32); cv2.polylines(BASE,[wire],False,(16,16,18),4,cv2.LINE_AA)
B=np.zeros((H,W),np.float32); [cv2.circle(B,p,9,1,-1,cv2.LINE_AA) for p in bulbs]; bg=cv2.GaussianBlur(B,(0,0),22)[...,None]*3.2; B=B[...,None]
F=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',s)
def layer(fn): i=Image.new('L',(W,H),0); fn(ImageDraw.Draw(i)); return np.array(i).astype(np.float32)/255
def spaced(d,t,f,cx,cy,g): 
    X=cx-(sum(f.getlength(c) for c in t)+g*(len(t)-1))/2
    for c in t: d.text((X,cy),c,255,font=f,anchor='lm'); X+=f.getlength(c)+g
ne=layer(lambda d:spaced(d,'RAAH',F('InterDisplay-SemiBold',104),238,1210,20)); ng=(cv2.GaussianBlur(ne,(0,0),9)*.9+cv2.GaussianBlur(ne,(0,0),38)*1.5)[...,None]; ne=ne[...,None]
NEON=ng*np.float32([95,130,235])+ne*np.float32([225,240,255])
def put(bg,pm,s,X,Y,sh=0,so=(20,28),b=18):
    o=cv2.warpAffine(pm,np.float32([[s,0,X],[0,s,Y]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR); a=np.clip(o[...,3:]/255,0,1)
    if sh: q=cv2.resize(cv2.GaussianBlur(cv2.warpAffine(cv2.resize(a[...,0],(W//4,H//4)),np.float32([[1,0,so[0]/4],[0,1,so[1]/4]]),(W//4,H//4)),(0,0),b/4),(W,H))[...,None]; bg=bg*(1-sh*q)
    return bg*(1-a)+np.clip(o[...,:3],0,255*a)
PAIR=[(0,'black','coat'),(33,'lea','burg'),(59,'green','knit'),(105,'puff','rag')]; PM={}
for _,a,b in PAIR:
    for z in (a,b): o=cv2.imread(z+'-c.png',-1).astype(np.float32); o[...,:3]=np.clip(o[...,:3]*np.float32([.93,.98,1.04])+(4 if z in('black','lea') else 2),0,255); o[...,:3]*=o[...,3:]/255; s=min(515/o.shape[1],640/o.shape[0]); PM[z]=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
def key(f):
    f=f.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; d=g-np.maximum(r,b); a=1-np.clip((d-28)/75,0,1); a=cv2.erode(a,np.ones((3,3)))*.5+a*.5; c=np.dstack([b,np.minimum(g,(r+b)/2+3),r]); l=c.mean(2,keepdims=True); mx=np.clip((l-62)/50,0,1); c=l+(c-l)*(.22+.78*mx); e=np.clip((1-cv2.GaussianBlur(a,(0,0),7))*2,0,1)[...,None]; c=c*np.float32([.92,1.0,1.10])*1.12+3+e*np.float32([18,38,62]); return np.dstack([np.clip(c,0,255)*a[...,None],a*255])
def tx(L,s):
    a=layer(lambda d:[d.text((540,178+j*(s+12)),t,255,font=F('Inter-ExtraBold',s),anchor='mm') for j,t in enumerate(L)])[...,None]; return a,cv2.GaussianBlur(a[...,0],(0,0),14)[...,None]
TX=[(0,tx(['31 December. Aur cart','abhi bhi khaali?'],80)),(82,tx(['Poora saal RAAH se','kuch nahi liya?'],80)),(154,tx(['Lao, phone do.','Order main karunga.'],84))]
rg=np.random.default_rng(4); COL=[(90,190,255),(120,120,255),(255,190,140),(200,230,255),(190,130,255)]
BU=[(t,X,Y,Rr,COL[i%5],rg.uniform(0,6.28,70),rg.uniform(.45,1,70)) for i,(t,X,Y,Rr) in enumerate([(-8,250,120,230),(6,860,110,250),(33,480,90,250),(38,950,420,200),(59,200,150,260),(66,560,560,220),(81,800,90,270),(98,300,90,230),(112,930,170,240),(130,520,120,250),(150,180,170,230),(156,840,110,280),(172,420,90,250),(186,960,300,220)])]
def fire(n):
    c=np.zeros((H//2,W//2,3),np.float32); fl=0
    for t,X,Y,Rr,co,an,sp in BU:
        a=(n-t)/30
        if not 0<=a<1.25: continue
        P=lambda q:np.stack([X+np.cos(an)*sp*Rr*(1-np.exp(-4.2*q)),Y+np.sin(an)*sp*Rr*(1-np.exp(-4.2*q))+95*q*q],1)/2
        fade=max(0,1-a/1.25)**1.3; p1,p0=P(a),P(max(0,a-.10)); fl+=max(0,1-a/.3)
        for u,v in zip(p0,p1): cv2.line(c,tuple(np.int32(u*8)),tuple(np.int32(v*8)),tuple(float(z)*fade for z in co),2,cv2.LINE_AA,3); cv2.circle(c,tuple(np.int32(v*8)),12,tuple(255*fade for _ in co),-1,cv2.LINE_AA,3)
        if a<.12: cv2.circle(c,(X//2,Y//2),int(26*(1-a/.12))+4,(255,255,255),-1)
    c=c+cv2.GaussianBlur(c,(0,0),5)*1.4+cv2.GaussianBlur(c,(0,0),22)*1.6; return cv2.resize(c,(W,H)),min(fl,1)
cap=cv2.VideoCapture('../ref9/0.mp4'); FR=[]
while True:
    ok,f=cap.read()
    if not ok: break
    FR.append(f)
S_,OX,OY=1.20,386,645; fs=np.zeros((H,W),np.float32); cv2.ellipse(fs,(850,1728),(205,28),7,0,360,1,-1); fs=cv2.GaussianBlur(fs,(0,0),16)[...,None]; BASE*=1-.5*fs
def frame(n):
    fw,fl=fire(n); o=BASE*(1+.10*fl)+fw*(.12+.88*tr)*G; fk=1 if n>9 or n in(3,4,7) else .35
    o=o+bg*np.float32([60,150,255])*(.55+.05*np.sin(n*.5))*.5+B*np.float32([200,235,255])+NEON*fk*.9
    t,a,b=[p for p in PAIR if n>=p[0]][-1]; q=n-t; e=1 if q>=5 or t==0 else [.80,.95,1.05,1.03,1.0][q]
    for z,cx in ((a,272),(b,808)):
        p=PM[z]; h,w=p.shape[:2]; cv2.line(o,(cx,RY+4),(cx,RY+36),(120,130,140),6,cv2.LINE_AA); cv2.ellipse(o,(cx,RY-3),(15,15),0,180,370,(150,165,180),6,cv2.LINE_AA); o=put(o,p,e,cx-w*e/2,RY+20,.45)
    o=put(o,key(FR[min(n,len(FR)-1)]),S_,OX,OY,.30,(-26,20),22); m,gl=[z for t,z in TX if n>=t][-1]; o=np.clip(o,0,255); return (o*(1-.72*np.clip(gl*1.6,0,1)))*(1-m)+253*m
if __name__=='__main__':
    if len(sys.argv)>1: cv2.imwrite('n.png',np.hstack([cv2.resize(np.clip(frame(n),0,255).astype(np.uint8),(480,853),interpolation=cv2.INTER_AREA) for n in (12,40,68,120,195)])); sys.exit()
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','../ref9/0.mp4','-map','0:v','-map','1:a','-t',str(END/30),'-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for n in range(END): p.stdin.write(np.clip(frame(n),0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print('done',END/30)
