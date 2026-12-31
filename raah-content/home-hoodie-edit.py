import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,25; OUT='/home/user/Testing/raah-content/RAAH_home_hoodie_reel.mp4'; HALF=1.6667; B0=1.11
C=[0]+[B0+HALF*i for i in range(9)]+[17.0]; fr=[int(round(c*FPS)) for c in C]
# shot -> (matte, background, flip, bg zoom)
SH=[(None,'p',0,1.0),('a','p',0,1.12),('b','l',0,1.25),('c','p',1,1.45),('d','r',0,1.2),('e','p',0,1.7),('f','l',1,1.4),('g','r',1,1.35),('h','p',1,1.15),(None,'p',0,1.3)]
BG={'p':('h/29019380.mp4',.1,2.7,.5),'r':('h/30418723.mp4',.5,7,.55),'l':('../nyv/34940618.mp4',18.4,6,.5)}
LINES=[(['رات','لمبی'],['راستہ'],['اپنا']),(['کالی','ہڈی'],['خاموش'],['پہچان']),(['شور','کم'],['انداز'],['زیادہ']),(['جہاں','چلے'],['وہی'],['گھر'])]
UF='fo/ArefRuqaa-Bold.ttf'; Y,X=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.62*np.clip(np.hypot((X-540)/880,(Y-900)/1240),0,1)**2)[...,None]
def bgs(k,n):
    f,t,d,sp=BG[k]; p=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-t',str(d),'-i',f,'-vf','fps=25,scale=-2:1920,crop=1080:1920','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE).stdout; F=np.frombuffer(p,np.uint8).reshape(-1,H,W,3); L=len(F); o=[]
    for i in range(n): q=(i*sp)%(2*L-2); q=q if q<L else 2*L-2-q; o.append(F[int(q)])          # ping-pong, never a jump
    return o
def words():
    f=ImageFont.truetype(UF,132); O=[]
    for b,L in enumerate(LINES):
        t=B0+b*2*HALF; k=0; T=[0,.417,.833,1.667]
        for r,ws in enumerate(L):
            x=[640,820,985][r]; y=[1130,1290,1450][r]
            for w in ws:
                i=Image.new('L',(W,H),0); ImageDraw.Draw(i).text((x,y),w,255,font=f,anchor='rs',direction='rtl',language='ur'); O.append((t+T[k],t+2*HALF-.10,np.array(i).astype(np.float32)/255)); x-=f.getlength(w,direction='rtl',language='ur')+30; k+=1
    return O
def paper(seed):
    r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); T=['LATE EDITION','WINTER','KARACHI','THE LONG WAY','NO SIGNAL','after dark','CLOSED','MIDNIGHT','the city never','RAAH','خبریں','رات','کراچی']; fs=['/usr/share/fonts/opentype/inter/Inter-Black.otf','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']
    for _ in range(4):
        t=T[r.integers(len(T))]; u=ord(t[0])>1000; f=ImageFont.truetype(UF if u else fs[r.integers(2)],int(r.integers(70,190))); i=Image.new('L',(1500,420),0); d=ImageDraw.Draw(i)
        for q in range(2): d.text((20,20+q*190),t,255,font=f)
        a=np.array(i.rotate(float(r.uniform(-24,24)),Image.BICUBIC,expand=True)).astype(np.float32)/255; h,w=a.shape; y,x=int(r.uniform(-h*.3,H-h*.5)),int(r.uniform(-w*.4,W-w*.4)); y0,x0=max(y,0),max(x,0); y1,x1=min(y+h,H),min(x+w,W); o[y0:y1,x0:x1]=np.maximum(o[y0:y1,x0:x1],a[y0-y:y1-y,x0-x:x1-x])
    n=cv2.resize(r.normal(0,1,(60,34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return cv2.GaussianBlur(o*np.clip(n*.8+.6,0,1),(0,0),1.6)
def glow(t,s=1.0):
    q=cv2.resize(t,(W//4,H//4),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),3.2)*1.5+cv2.GaussianBlur(q,(0,0),11)*1.5,(W,H))*s
def grade(g):
    l=(g@np.float32([.11,.59,.30]))[...,None]; g=l+(g-l)*.62; t=np.clip(l*1.5,0,1); return g*(np.float32([1.12,1.02,.88])*(1-t)+np.float32([.86,.98,1.12])*t)
def seg(a):
    i,pv=a; cv2.setNumThreads(1); m,bk,fl,z=SH[i]; f0,f1=fr[i],fr[i+1]; n=f1-f0; G=bgs(bk,n); WD=words(); P={}
    if m: Z=np.load(f'mt/{m}.npz'); F,A=Z['F'],Z['A']
    if i==len(SH)-1:
        im=Image.new('L',(W,H),0); ImageDraw.Draw(im).text((540,960),'راہ',255,font=ImageFont.truetype(UF,330),anchor='mm',direction='rtl',language='ur'); RU=np.array(im).astype(np.float32)/255
        im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',112); x=540-(sum(f.getlength(c) for c in 'RAAH')+3*40)/2
        for c in 'RAAH': d.text((x,960),c,255,font=f,anchor='lm'); x+=f.getlength(c)+40
        RE=np.array(im).astype(np.float32)/255
    out=[]
    for j in (range(n) if not pv else (int(n*.45),int(n*.92))):
        N=f0+j; t=N/FPS; g=G[j].astype(np.float32)/255; g=g[:,::-1] if fl else g; zz=z+.05*j/n; g=cv2.warpAffine(g,np.float32([[zz,0,540*(1-zz)],[0,zz,1000*(1-zz)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
        if m: g=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),4.5),(W,H))
        g=grade(g)*(.95 if bk=='p' else .62); g=g/(1+.35*g)
        if m:
            q=min(j,len(F)-1); s=1.5*(1.0+.03*j/n); M=np.float32([[s,0,540-360*s],[0,s,H-1280*s]]); x=cv2.warpAffine(F[q],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255; al=np.clip(cv2.warpAffine(A[q],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255,0,1)
            al=np.clip((al-.18)/.74,0,1); x=np.clip(x+.5*(x-cv2.GaussianBlur(x,(0,0),2)),0,1); lx=x.mean(2,keepdims=True); al=al*(1-np.clip((lx[...,0]-.40)/.10,0,1)*np.clip((.10-(x[...,2]-x[...,0]))/.05,0,1)); 
            if m in('b','e'): lo=cv2.GaussianBlur(x,(0,0),1.2); ed_=1-cv2.erode((al>.5).astype(np.float32),np.ones((61,61),np.uint8)); ed_=np.maximum(ed_,((Y>1050)&(m=='e')).astype(np.float32)); al=al*(1-ed_*np.clip((lo.mean(2)-.155)/.07,0,1)*np.clip((.085-(lo[...,2]-lo[...,0]))/.04,0,1)); al=cv2.GaussianBlur(al,(0,0),1.3)
            sk=np.clip((x[...,2]-x[...,0]-.05)/.09,0,1)*np.clip((lx[...,0]-.10)/.12,0,1); sk=cv2.GaussianBlur(cv2.morphologyEx(sk,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8)),(0,0),7)[...,None]
            cl=lx+(x-lx)*.12; cl=np.clip(cl-.010,0,1)**.86*1.02*np.float32([1.02,1.0,.985]); face=np.clip(x,0,1)**1.08*np.float32([.80,.86,.92])*.96; body=cl*(1-sk)+face*sk
            sm=cv2.resize(cv2.GaussianBlur(cv2.resize(al,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),6),(W,H)); rim=np.clip((1-sm)*2.0-.25,0,1)**1.3*al; side=np.clip((X-540)/430*(-1 if fl else 1),-1,1); top=np.clip(1.25-Y/1500,.25,1); col=np.where(side[...,None]>0,np.float32([.95,.88,.74]),np.float32([.62,.76,.96]))
            body=body*(.88+.12*top[...,None])+rim[...,None]*col*(.20+.20*np.abs(side))[...,None]*top[...,None]; g=g*(1-.35*cv2.GaussianBlur(sm,(0,0),20)[...,None])*(1-al[...,None])+body*al[...,None]
        g=1-(1-np.clip(g,0,1))**1.16; g=g*VG
        if i==0: g=g*min(1,j/16)
        if i==len(SH)-1: g=g*max(.10,1-j/9)
        sd=N//14; u=(N%14)/14; e=np.sin(np.pi*min(1,max(0,u)))**.7
        if sd not in P: P.clear(); P[sd]=paper(sd)
        pp=P[sd][...,None]*e*((1-.92*al[...,None]) if m else 1); g=g*(1-.34*pp)+pp*np.clip(.10-g,0,.1)*.55
        r=np.random.default_rng(sd*7+1); 
        for _ in range(2): xx=r.uniform(40,W-40)+3*np.sin(N*.7); g=g+np.exp(-((X[:1]-xx)/1.1)**2)[...,None]*.055*(.5+.5*np.sin(Y/240+sd))[...,None]
        TX=np.zeros((H,W),np.float32)
        for a0,b0,wm in WD:
            if a0-.02<=t<b0:
                k=(t-a0)*FPS; bl=max(0,15*(1-k/5)); w=cv2.GaussianBlur(wm,(0,0),bl)*1.35 if bl>.6 else wm; TX=np.maximum(TX,np.clip(w,0,1)*min(1,(k+1.4)/3)*min(1,(b0-t)/.14))
        if i==len(SH)-1:
            k=j/FPS; q=min(1,k/.2)*np.clip((1.02-k)/.20,0,1); w=RU if k>.22 else cv2.GaussianBlur(RU,(0,0),max(.7,16*(1-k/.22))); TX=np.maximum(TX,np.clip(w*1.1,0,1)*q); q=np.clip((k-1.08)/.22,0,1)*np.clip((n/FPS-k)/.25,0,1); TX=np.maximum(TX,RE*q)
        if TX.max()>0: gl=glow(TX)[...,None]; g=1-(1-np.clip(g,0,1))*(1-np.clip(gl*np.float32([1,.97,.93])*.50,0,.8)); g=g*(1-TX[...,None])+TX[...,None]*np.float32([1,1,.985])
        gr=cv2.resize(np.random.default_rng(N).normal(0,1,(H//2,W//2)).astype(np.float32),(W,H))[...,None]; out.append(np.clip((g+gr*.016)*255,0,255).astype(np.uint8))
    if pv: return np.hstack([cv2.resize(o,(260,462),interpolation=cv2.INTER_AREA) for o in out])
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'seg/{i:02d}.mp4'],stdin=subprocess.PIPE)
    for o in out: p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=='__main__':
    pv=sys.argv[1]=='prev'; ids=[int(v) for v in sys.argv[2:]] or list(range(len(SH)))
    with ProcessPoolExecutor(4) as e: R=list(e.map(seg,[(i,pv) for i in ids]))
    if pv: R+=[np.zeros_like(R[0])]*(-len(R)%5); cv2.imwrite('pv.png',np.vstack([np.hstack(R[k:k+5]) for k in range(0,len(R),5)]))
    else: print(ids,R)
