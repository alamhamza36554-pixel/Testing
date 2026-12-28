import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from v import view
W,H=1080,1920; FPS=30; OUT='/home/user/Testing/raah-content/RAAH_cat_hoodie_reel.mp4'; END=204; TOT=268
room=view(cv2.imread('brown_photostudio_02.jpg'),-93,-7,80,W,H).astype(np.float32); room=np.clip(room*1.16+4,0,250); room=cv2.GaussianBlur(room,(0,0),1.1)
# hoodie cutout
h=cv2.imread('../car/raah-burgundy-oversized-hoodie-1-p.png').astype(np.float32); sat=h.max(2)-h.min(2); m=((sat>42)|(h.mean(2)<90)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8); m=(cv2.GaussianBlur(m.astype(np.float32),(0,0),3)>.55).astype(np.uint8); x0,y0,hw,hh=cv2.boundingRect(m); ha=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1); hp=np.dstack([h*ha[...,None],ha*255])[y0:y0+hh,x0:x0+hw]
def put(bg,pm,s,x,y,sh=0,so=(16,22),sb=16):
    M=np.float32([[s,0,x],[0,s,y]]); o=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); a=np.clip(o[...,3:]/255,0,1)
    if sh: k=cv2.GaussianBlur(cv2.warpAffine(a[...,0],np.float32([[1,0,so[0]],[0,1,so[1]]]),(W,H)),(0,0),sb)[...,None]; bg=bg*(1-sh*k)
    return bg*(1-a)+np.clip(o[...,:3],0,255*a)
def key(f):
    f=f.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; d=g-np.maximum(r,b); a=1-np.clip((d-28)/75,0,1); a=cv2.erode(a,np.ones((3,3)))*.5+a*.5; g2=np.minimum(g,(r+b)/2+3); c=np.dstack([b,g2,r]); L=c.mean(2,keepdims=True); mx=c.max(2,keepdims=True); k=np.clip((L-62)/50,0,1); c=(L+(c-L)*(.22+.78*k)); c=np.clip(c*.98+2,0,255); return np.dstack([c*a[...,None],a*255])
SC,OX,OY=1.5,213,290; peg=(262,505); HS=500/hw
wall=room.copy(); cv2.circle(wall,peg,13,(38,38,42),-1,cv2.LINE_AA); cv2.circle(wall,(peg[0]-3,peg[1]-4),4,(120,120,125),-1,cv2.LINE_AA)
hung=put(wall.copy(),hp,HS,peg[0]-250,peg[1]-12,.34,(20,28),20)
ft=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s)
def txt(L,size=70):
    i=Image.new('L',(W,H),0); d=ImageDraw.Draw(i); f=ft(size)
    for k,t in enumerate(L): d.text((540,262+k*(size+14)),t,255,font=f,anchor='mm')
    f=ft(38); X=540-(sum(f.getlength(c) for c in 'RAAH')+3*10)/2
    for c in 'RAAH': d.text((X,1796),c,255,font=f); X+=f.getlength(c)+10
    a=np.array(i).astype(np.float32)[...,None]/255; return a,cv2.GaussianBlur(a[...,0],(0,0),9)[...,None]
TX=[(0,txt(['His new hoodie','just arrived.'])),(80,txt(['Not even','that nice.'])),(154,txt(['Give.'],96)),(END,txt(['Mine now.'],96))]
def words(o,n): a,g=[t for q,t in TX if n>=q][-1]; return (o*(1-.55*np.clip(g*1.5,0,1)))*(1-a)+252*a
cap=cv2.VideoCapture('../ref9/0.mp4'); FR=[]
while True:
    ok,f=cap.read()
    if not ok: break
    FR.append(f)
floor=np.zeros((H,W),np.float32); cv2.ellipse(floor,(760,1600),(230,30),6,0,360,1,-1); floor=cv2.GaussianBlur(floor,(0,0),20)[...,None]
hm=np.zeros((1280,720),np.float32); cv2.fillPoly(hm,[np.int32([(205,255),(470,255),(462,400),(438,468),(385,512),(300,512),(256,470),(232,400)])],1); hm=cv2.GaussianBlur(hm,(0,0),5)[...,None]
chin=np.zeros((H,W),np.float32); cv2.ellipse(chin,(705,975),(105,26),0,0,360,1,-1); chin=cv2.GaussianBlur(chin,(0,0),13)[...,None]
def frame(n):
    if n<END: return words(put(hung*(1-.42*floor),key(FR[min(n,len(FR)-1)]),SC,OX,OY),n)
    k=n-END; c=key(FR[k%70]); p=min(1,k/5); b=1+.07*np.sin(np.pi*p)*(k<6); bob=5*np.sin(k*.42)
    o=wall*(1-.42*floor); legs=c.copy(); legs[:770]=0; o=put(o,legs,1.5,OX-78,OY+4); w=690*b; s=w/hw; X=705-w/2; Y=800+bob-(b-1)*260; o=put(o,hp,s,X,Y,.22,(12,20),18)
    hs=1.5; o=o*(1-.45*chin); return words(put(o,c*hm,hs,X+w/2-342*hs+2,Y+.232*w-492*hs),n)
if len(sys.argv)>1:
    P=[cv2.resize(np.clip(frame(n),0,255).astype(np.uint8),(400,711),interpolation=cv2.INTER_AREA) for n in (12,40,110,195,215)]; cv2.imwrite('p.png',np.hstack(P)); sys.exit()
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','../ref9/0.mp4','-filter_complex',f'[1:a]asplit=2[a][b];[a]atrim=0:{END/30},asetpts=PTS-STARTPTS,afade=t=out:st={END/30-.05}:d=0.05[x];[b]atrim=0:{(TOT-END)/30},asetpts=PTS-STARTPTS,afade=t=out:st=1.8:d=0.3[y];[x][y]concat=n=2:v=0:a=1[o]','-map','0:v','-map','[o]','-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n in range(TOT): p.stdin.write(np.clip(frame(n),0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('done',TOT/30)
