import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from v import view
W,H=1080,1920; FPS=30; OUT='/home/user/Testing/raah-content/RAAH_year_end_cat_reel.mp4'; END=204; TOT=246
room=view(cv2.imread('../cat/brown_photostudio_02.jpg'),-93,-7,80,W,H).astype(np.float32); room=np.clip(room*1.16+4,0,250); room=cv2.GaussianBlur(room,(0,0),1.1)
def put(bg,pm,s,x,y,sh=0,so=(16,22),sb=16):
    M=np.float32([[s,0,x],[0,s,y]]); o=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); a=np.clip(o[...,3:]/255,0,1)
    if sh: k=cv2.GaussianBlur(cv2.warpAffine(a[...,0],np.float32([[1,0,so[0]],[0,1,so[1]]]),(W,H)),(0,0),sb)[...,None]; bg=bg*(1-sh*k)
    return bg*(1-a)+np.clip(o[...,:3],0,255*a)
def key(f):
    f=f.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; d=g-np.maximum(r,b); a=1-np.clip((d-28)/75,0,1); a=cv2.erode(a,np.ones((3,3)))*.5+a*.5; g2=np.minimum(g,(r+b)/2+3); c=np.dstack([b,g2,r]); L=c.mean(2,keepdims=True); mx=c.max(2,keepdims=True); k=np.clip((L-62)/50,0,1); c=(L+(c-L)*(.22+.78*k)); c=np.clip(c*.98+2,0,255); return np.dstack([c*a[...,None],a*255])
SC,OX,OY=1.35,300,440
SET=[['black','coat','green','knit'],['lea','rag','burg','puff']]; IN=[[6,33,59,81],[98,110,122,134]]; CX=[142,407,673,938]; RY=446
PM={}
for r in SET:
    for k in r: o=cv2.imread(k+'.png',-1).astype(np.float32); o[...,:3]*=o[...,3:]/255; f=min(252/o.shape[1],372/o.shape[0]); PM[k]=cv2.resize(o,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)
bar=np.zeros((H,W),np.uint8); cv2.rectangle(bar,(0,RY-6),(W,RY+6),255,-1); bs=cv2.GaussianBlur(np.roll(bar,22,0).astype(np.float32)/255,(0,0),9)[...,None]
room=room*(1-.30*bs); room[RY-6:RY+7]=np.interp(np.arange(13),[0,3,12],[60,105,22])[:,None,None]
def item(o,k,c,q):
    e=1 if q>=5 else [.55,.86,1.08,1.05,1.0][q]; p=PM[k]; h,w=p.shape[:2]; y=RY+16
    cv2.line(o,(CX[c],RY+6),(CX[c],y+18),(45,45,48),5,cv2.LINE_AA); cv2.ellipse(o,(CX[c],RY-2),(13,13),0,180,370,(45,45,48),5,cv2.LINE_AA); return put(o,p,e,CX[c]-w*e/2,y,.30,(12,18),12)
floor=np.zeros((H,W),np.float32); cv2.ellipse(floor,(795,1625),(205,27),6,0,360,1,-1); floor=cv2.GaussianBlur(floor,(0,0),20)[...,None]
memo={}
def rail(n):
    st=[]
    for c in range(4):
        t=1 if n>=IN[1][c] else 0
        if n>=IN[t][c]: st.append((SET[t][c],c,min(5,n-IN[t][c])))
    key_=tuple(st)
    if key_ not in memo:
        o=room.copy()
        for k,c,q in st: o=item(o,k,c,q)
        memo.clear(); memo[key_]=o*(1-.42*floor)
    return memo[key_]
ft=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s)
def txt(L,size=70):
    i=Image.new('L',(W,H),0); d=ImageDraw.Draw(i); f=ft(size)
    for k,t in enumerate(L): d.text((540,262+k*(size+14)),t,255,font=f,anchor='mm')
    f=ft(44); X=235-(sum(f.getlength(c) for c in 'RAAH')+3*10)/2
    for c in 'RAAH': d.text((X,1800),c,255,font=f); X+=f.getlength(c)+10
    a=np.array(i).astype(np.float32)[...,None]/255; return a,cv2.GaussianBlur(a[...,0],(0,0),9)[...,None]
TX=[(0,txt(['2026 khatam','ho gaya!'],82)),(82,txt(['Aur tum ne RAAH se','kuch nahi liya?'],76)),(154,txt(['Lao, phone do.','Order main karunga.'],80))]
card=np.full((H,W,3),14,np.float32); _i=Image.new('L',(W,H),0); _d=ImageDraw.Draw(_i); _f=ft(118); _x=540-(sum(_f.getlength(c) for c in 'RAAH')+3*28)/2
for c in 'RAAH': _d.text((_x,850),c,255,font=_f); _x+=_f.getlength(c)+28
_d.text((540,1040),'2027, naye kapron mein.',210,font=ft(46),anchor='mm'); _a=np.array(_i).astype(np.float32)[...,None]/255; card=card*(1-_a)+250*_a
def words(o,n): a,g=[t for q,t in TX if n>=q][-1]; return (o*(1-.55*np.clip(g*1.5,0,1)))*(1-a)+252*a
cap=cv2.VideoCapture('../ref9/0.mp4'); FR=[]
while True:
    ok,f=cap.read()
    if not ok: break
    FR.append(f)
hm=np.zeros((1280,720),np.float32); cv2.fillPoly(hm,[np.int32([(205,255),(470,255),(462,400),(438,468),(385,512),(300,512),(256,470),(232,400)])],1); hm=cv2.GaussianBlur(hm,(0,0),5)[...,None]
_c=np.zeros((H,W),np.float32); cv2.ellipse(_c,(705,975),(105,26),0,0,360,1,-1); _c=cv2.GaussianBlur(_c,(0,0),13)[...,None]
def frame(n):
    if n>=END: return card
    return words(put(rail(n),key(FR[min(n,len(FR)-1)]),SC,OX,OY),n)
if len(sys.argv)>1:
    P=[cv2.resize(np.clip(frame(n),0,255).astype(np.uint8),(400,711),interpolation=cv2.INTER_AREA) for n in (20,75,112,150,190,215)]; cv2.imwrite('p.png',np.hstack(P)); sys.exit()
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','../ref9/0.mp4','-filter_complex',f'[1:a]asplit=2[a][b];[a]atrim=0:{END/30},asetpts=PTS-STARTPTS,afade=t=out:st={END/30-.05}:d=0.05[x];[b]atrim=0:{(TOT-END)/30},asetpts=PTS-STARTPTS,afade=t=out:st=1.0:d=0.4[y];[x][y]concat=n=2:v=0:a=1[o]','-map','0:v','-map','[o]','-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n in range(TOT): p.stdin.write(np.clip(frame(n),0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('done',TOT/30)
