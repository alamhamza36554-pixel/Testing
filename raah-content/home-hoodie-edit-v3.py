import cv2,numpy as np,subprocess,sys,json
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
W,H,FY=1080,810,555; FPS=25; OUT='/home/user/Testing/raah-content/RAAH_home_hoodie_v3.mp4'; HALF=1.6667; B0=1.11; UF='fo/ArefRuqaa-Bold.ttf'
C=[0]+[B0+HALF*i for i in range(9)]+[16.8]; fr=[int(round(c*FPS)) for c in C]; D='../hd/'
# clip, start, speed, crop centre x,y and height as fractions, exposure
SH=[('11349329',4.2,1,.50,.50,.42,1.7),('7230281',11.80,1,.50,.34,.68,.85),('7230281',22.35,1,.55,.40,.80,.80),('3894712',3.75,1,.52,.34,.40,1.85),('13643106',1.2,1,.56,.52,.88,1.3),
    ('7230281',10.05,1,.42,.42,.78,.80),('8102530',4.9,1,.50,.50,.96,.95),('7230281',24.0,1,.52,.42,.84,.80),('11349329',8.5,1,.55,.50,.42,1.7),('11349329',1.0,1,.5,.5,.42,.5)]
LY=json.load(open('words.json')); Y,X=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.50*np.clip(np.hypot((X-540)/680,(Y-405)/520),0,1)**2)[...,None]
def read(i,n):
    f,t,sp,cx,cy,h,ex=SH[i]; w0,h0=[int(v) for v in subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',D+f+'.mp4'],capture_output=True,text=True).stdout.strip().split(',')[:2]]
    ch=h0*h; cw=ch*4/3
    if cw>w0: cw=w0; ch=cw*3/4
    x=int(np.clip(cx*w0-cw/2,0,w0-cw))//2*2; y=int(np.clip(cy*h0-ch/2,0,h0-ch))//2*2
    p=subprocess.run(['ffmpeg','-loglevel','error','-threads','2','-ss',str(t),'-i',D+f+'.mp4','-vf',f'crop={int(cw)//2*2}:{int(ch)//2*2}:{x}:{y},scale={W}:{H}:flags=lanczos,setpts=(PTS-STARTPTS)/{sp},fps=25','-t',str(n/25+.3),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,check=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,H,W,3); assert len(F)>=n,(i,len(F),n); return F[:n]
def unlogo(f):                                   # small bright red marks (cap, chest) sink into the cloth; the wide red light stays
    r=f[...,2].astype(np.int16)-np.maximum(f[...,1],f[...,0]); r=np.clip(r,0,255).astype(np.uint8); th=cv2.morphologyEx(r,cv2.MORPH_TOPHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); m=cv2.dilate((th>13).astype(np.uint8),np.ones((7,7),np.uint8)); k=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]; return (f*(1-k)+cv2.medianBlur(cv2.erode(f,np.ones((13,13),np.uint8)),15)*k).astype(np.uint8)
def plain(f):            # thin light print on dark cloth is filled with the cloth around it; the bright wall is left alone
    l=f.mean(2).astype(np.float32); base=cv2.morphologyEx(l.astype(np.uint8),cv2.MORPH_OPEN,np.ones((23,23),np.uint8)); wide=cv2.GaussianBlur(l,(0,0),26); dark=np.clip((52-wide)/14,0,1)*(Y>330); th=l-base; sat=f.max(2).astype(np.float32)-f.min(2); skin=np.clip((f[...,2].astype(np.float32)-f[...,0]-12)/10,0,1); m=((th>5)|(sat>22)).astype(np.float32)*dark*(1-cv2.dilate(skin,np.ones((9,9))))
    k=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7))),(0,0),3)*1.2,0,1)[...,None]; q=cv2.GaussianBlur(cv2.erode(f,np.ones((19,19),np.uint8)),(0,0),7); return (f*(1-k)+q*k).astype(np.uint8)
def grade(f,i):
    ex=SH[i][6]; g=f.astype(np.float32)/255; g=np.clip(g-.020,0,1)*ex; l=(g@np.float32([.11,.59,.30]))[...,None]; sat={'7230281':.55,'16538871':.62,'8102530':.55}.get(SH[i][0],.45); g=l+(g-l)*sat; cool=np.clip((g[...,0:1]-g[...,2:3])*14+.25,0,1) if SH[i][0] in('7230281','3894712') else 0; g=g*(1-cool)+l*cool*.80; t=np.clip(l*1.8,0,1); cs=np.float32([1.12,1.02,.90]) if SH[i][0] not in('7230281','3894712') else np.float32([1.0,1.0,1.0]); g=g*(cs*(1-t)+np.float32([.90,.98,1.09])*t); g=1-np.exp(-1.5*g); return np.clip(g*1.12-.035,0,1)
def words():
    O=[]; f=ImageFont.truetype(UF,104)
    for b in LY:
        for r,row in enumerate(b['rows']):
            x=[560,740,1000][r]; y=[285,425,580][r]
            for w,t in row:
                i=Image.new('L',(W,H),0); ImageDraw.Draw(i).text((x,y),w,255,font=f,anchor='rs',direction='rtl',language='ur'); O.append((t,b['end'],np.array(i).astype(np.float32)/255)); x-=f.getlength(w,direction='rtl',language='ur')+22
    return O
def paper(seed):
    r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); T=['LATE EDITION','WINTER','KARACHI','THE LONG WAY','NO SIGNAL','after dark','CLOSED','MIDNIGHT','THE CITY NEVER','RAAH','خبریں','کراچی']; fs=['/usr/share/fonts/opentype/inter/Inter-Black.otf','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']
    for _ in range(4):
        t=T[r.integers(len(T))]; f=ImageFont.truetype(UF if ord(t[0])>1000 else fs[r.integers(2)],int(r.integers(50,130))); i=Image.new('L',(1200,300),0); d=ImageDraw.Draw(i); [d.text((15,10+q*135),t,255,font=f) for q in range(2)]
        a=np.array(i.rotate(float(r.uniform(-22,22)),Image.BICUBIC,expand=True)).astype(np.float32)/255; h,w=a.shape; y,x=int(r.uniform(-h*.3,H-h*.5)),int(r.uniform(-w*.3,W-w*.4)); y0,x0=max(y,0),max(x,0); y1,x1=min(y+h,H),min(x+w,W); o[y0:y1,x0:x1]=np.maximum(o[y0:y1,x0:x1],a[y0-y:y1-y,x0-x:x1-x])
    n=cv2.resize(r.normal(0,1,(26,34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return cv2.GaussianBlur(o*np.clip(n*.8+.6,0,1),(0,0),1.3)
def glow(t): q=cv2.resize(t,(W//3,H//3),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),3)*1.4+cv2.GaussianBlur(q,(0,0),10)*1.4,(W,H))
def seg(a):
    i,pv=a; cv2.setNumThreads(1); f0,f1=fr[i],fr[i+1]; n=f1-f0; F=read(i,n); WD=words(); P={}; last=i==len(SH)-1
    if last:
        im=Image.new('L',(W,H),0); ImageDraw.Draw(im).text((540,405),'راہ',255,font=ImageFont.truetype(UF,290),anchor='mm',direction='rtl',language='ur'); RU=np.array(im).astype(np.float32)/255; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',104); x=540-(sum(f.getlength(c) for c in 'RAAH')+3*36)/2
        for c in 'RAAH': d.text((x,405),c,255,font=f,anchor='lm'); x+=f.getlength(c)+36
        RE=np.array(im).astype(np.float32)/255
    out=[]
    for j in (range(n) if not pv else (int(n*.3),int(n*.9))):
        N=f0+j; t=N/FPS; g=plain(F[j]) if SH[i][0]=='7230281' else F[j]; z=1+.045*j/n; g=cv2.warpAffine(g,np.float32([[z,0,540*(1-z)],[0,z,405*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); g=grade(g,i)*VG
        if i==0: g=g*min(1,j/12)
        if last: g=g*max(.25,1-j/9)
        sd=N//14; e=np.sin(np.pi*(N%14)/14)**.7
        if sd not in P: P.clear(); P[sd]=paper(sd)
        pp=P[sd][...,None]*e*np.clip((cv2.GaussianBlur(g.mean(2),(0,0),9)[...,None]-.05)/.10,.12,1); g=g*(1-.22*pp)+pp*np.clip(.12-g,0,.12)*.5; r=np.random.default_rng(sd*7+1)
        for _ in range(2): xx=r.uniform(40,W-40)+2*np.sin(N*.7); g=g+np.exp(-((X[:1]-xx)/1.0)**2)[...,None]*.07*(.5+.5*np.sin(Y/170+sd))[...,None]
        TX=np.zeros((H,W),np.float32)
        for a0,b0,wm in WD:
            if a0-.02<=t<b0: k=(t-a0)*FPS; bl=max(0,12*(1-k/5)); w=cv2.GaussianBlur(wm,(0,0),bl)*1.35 if bl>.6 else wm; TX=np.maximum(TX,np.clip(w,0,1)*min(1,(k+1.4)/3)*min(1,(b0-t)/.14))
        if last:
            k=j/FPS; q=min(1,k/.2)*np.clip((1.02-k)/.2,0,1); w=RU if k>.22 else cv2.GaussianBlur(RU,(0,0),max(.7,14*(1-k/.22))); TX=np.maximum(TX,np.clip(w*1.1,0,1)*q); TX=np.maximum(TX,RE*np.clip((k-1.08)/.2,0,1)*np.clip((n/FPS-k)/.25,0,1))
        if TX.max()>0: gl=glow(TX)[...,None]; g=g*(1-.25*np.clip(cv2.GaussianBlur(TX,(0,0),16)[...,None]*2,0,1)); g=1-(1-np.clip(g,0,1))*(1-np.clip(gl*np.float32([1,.97,.93])*.5,0,.8)); g=g*(1-TX[...,None])+TX[...,None]*np.float32([1,1,.985])
        gr=cv2.resize(np.random.default_rng(N).normal(0,1,(H//2,W//2)).astype(np.float32),(W,H))[...,None]; o=np.zeros((1920,W,3),np.uint8); o[FY:FY+H]=np.clip((g+gr*.020)*255,0,255); out.append(o)
    if pv: return np.hstack([cv2.resize(o[FY-40:FY+H+40],(440,363),interpolation=cv2.INTER_AREA) for o in out])
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'sg2/{i}.mp4'],stdin=subprocess.PIPE)
    for o in out: p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=='__main__':
    pv=sys.argv[1]=='prev'; ids=[int(v) for v in sys.argv[2:]] or list(range(len(SH)))
    with ProcessPoolExecutor(4) as e: R=list(e.map(seg,[(i,pv) for i in ids]))
    if pv: R+=[np.zeros_like(R[0])]*(-len(R)%2); cv2.imwrite('p3.png',np.vstack([np.hstack(R[k:k+2]) for k in range(0,len(R),2)]))
    else: print(ids,R)
