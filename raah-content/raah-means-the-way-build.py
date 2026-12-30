import sys,subprocess,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
import f2
W,H,FPS,N=1080,1920,25,400; OUT='/home/user/Testing/raah-content/RAAH_means_the_way.mp4'
# light bursts (start, end, strength) sit on the hits of the chosen sound; words sit in its silences
B=[(.08,.38,.30),(.60,1.12,.55),(2.42,2.92,.85),(4.62,7.12,1.0),(9.34,11.86,1.25)]
TXT=[(1.25,2.40,'Nobody gave us a map.',78),(3.05,4.56,'Some nights, we got lost.',78),(7.32,9.22,'We kept going.',78),(12.05,14.05,'RAAH means the way.',90)]
CREW=(10.05,11.62)
def env(t):
    v=0
    for a,b,s in B:
        if a-.05<t<b+.3: v=max(v,s*np.clip((t-a)/.07,0,1)*(1 if t<b else np.exp(-(t-b)/.07)))
    return v
def prep():
    R=f2.read('10451977',.6,290,1.0,(3840,2160)); L=f2.read('34940618',.4,150,1.0,(1080,1920)); C=[]
    for k,f in enumerate(R): x=int(f.shape[1]*(.30+.45*((k*.013)%1))); C.append(f[:,x:x+36].astype(np.float32).mean(1))
    for k,f in enumerate(L): x=int(80+ (k*31)%900); C.append(f[:,x:x+36].astype(np.float32).mean(1)*1.1)
    C=np.array(C)/255; C=C/np.percentile(C,99.7,axis=(1,2),keepdims=True).clip(.12); np.save('cols.npy',C.astype(np.float32))
    F=f2.unprint(f2.read('7271350',6.0,42,.9,(2160,3840))); np.save('crew.npy',np.array(F))
y=np.arange(H,dtype=np.float32); X=np.linspace(-1,1,W,dtype=np.float32)
F_=lambda s,b=False:ImageFont.truetype('/usr/share/fonts/opentype/inter/'+('InterDisplay-SemiBold.otf' if b else 'InterDisplay-Medium.otf'),s)
def words(items):
    i=Image.new('L',(W,H),0); d=ImageDraw.Draw(i)
    for t,s,yy in items: d.text((540,yy),t,255,font=F_(s,s>70),anchor='mm')
    return np.array(i).astype(np.float32)[...,None]/255
def raah(yy=1700,s=40,g=16):
    i=Image.new('L',(W,H),0); d=ImageDraw.Draw(i); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s); x=540-(sum(f.getlength(c) for c in 'RAAH')+3*g)/2
    for c in 'RAAH': d.text((x,yy),c,255,font=f,anchor='lm'); x+=f.getlength(c)+g
    return np.array(i).astype(np.float32)[...,None]/255
def streak(n,C):
    t=n/FPS; e=env(t)
    if e<.004: return np.zeros((H,W,3),np.float32)
    # average neighbouring columns: light travels, it does not strobe
    k=n%len(C); c=(C[k]*.5+C[k-1]*.3+C[k-2]*.2); r=np.random.default_rng(n//3); 
    sh=int(230*np.sin(n*.11)); c=np.roll(c,sh+H//2-int(np.argmax(cv2.GaussianBlur(c.mean(1)[:,None].astype(np.float32),(1,181),30))),0)
    l=c.mean(1,keepdims=True); tint=np.float32([1.0,.80,.74]); c=(c*.35+l*tint*.65)
    wd=70+330*min(e,1.25)**1.6*(.8+.2*np.sin(n*.23)); g=np.exp(-np.abs((y-960)/wd)**1.35)[:,None]; hot=np.exp(-((y-960)/(5+9*e))**2)[:,None]*tint*1.5; halo=np.exp(-((y-960)/(wd*.55))**2)[:,None]*tint*.20
    col=(c**1.25*g*1.55+halo+hot)*min(e,1.05); d=(-1 if (n//31)%2 else 1); hx=.70+.42*np.exp(-((X-d*(-1+2*((n*.045)%1)))/.55)**2); return col[:,None,:]*hx[None,:,None]
def frame(n,C,crew,T,R0,E0):
    t=n/FPS; o=streak(n,C)
    if CREW[0]<t<CREW[1]:
        u=(t-CREW[0])/(CREW[1]-CREW[0]); vis=np.sin(np.pi*u)**.6; f=crew[min(int((t-CREW[0])*FPS),len(crew)-1)]; M=np.float32([[1.28,0,540-1.28*575],[0,1.28,960-1.28*905]]); g=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC); g=f2.grade(f2.cool(g),1.0)*f2.VG*np.float32([1.10,1.0,.93])
        k=int(560*(1-min(1,vis*1.25))**1.3)|1
        if k>2: g=cv2.blur(g,(k,1),borderType=cv2.BORDER_REFLECT)
        o=o*(1-.80*vis)+g*vis*1.05
    for i,(a,b,s,z) in enumerate(TXT):
        if a<=t<=b: q=min(1,(t-a)/.22)*min(1,(b-t)/.16); o=o*(1-T[i]*q)+T[i]*q*.95
    if t>=14.12:
        q=min(1,(t-14.12)/.10); z=min(1,(t-14.12)/.55); z=1-(1-z)**3; ln=np.exp(-((y-1090)/2.2)**2)[:,None]+.22*np.exp(-((y-1090)/26)**2)[:,None]; wx=1/(1+np.exp((np.abs(X)-.62*z)*38)); o=o+ln[:,None,:]*wx[None,:,None]*np.float32([1,.86,.80])*q*.9; f=1 if t<15.7 else max(0,1-(t-15.7)/.28); o=(o*(1-E0*q)+E0*q*.96)*f
    g=np.random.default_rng(7000+n).normal(0,1,(H//2,W//2)).astype(np.float32); return np.clip((o+cv2.resize(g,(W,H))[...,None]*.007)*255,0,255).astype(np.uint8)
def part(a):
    i,ns,pv=a; cv2.setNumThreads(1); C=np.load('cols.npy'); crew=np.load('crew.npy',mmap_mode='r'); T=[words([(s,z,960)]) for _,_,s,z in TXT]; E0=np.maximum(words([('2027.',150,900),('Find yours.',76,1195)]),raah())
    if pv: return [cv2.resize(frame(n,C,crew,T,None,E0),(216,384),interpolation=cv2.INTER_AREA) for n in ns]
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'seg/w{i}.mp4'],stdin=subprocess.PIPE)
    for n in ns: p.stdin.write(frame(n,C,crew,T,None,E0).tobytes())
    p.stdin.close(); p.wait(); return len(ns)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='prep': prep()
    elif m=='prev':
        L=[int(q*25) for q in (.2,.8,1.8,2.6,2.8,3.6,4.7,5.3,5.9,6.5,7.0,8.2,9.5,9.9,10.3,10.6,10.9,11.3,11.6,11.8,12.9,14.2,14.6,15.3)]
        with ProcessPoolExecutor(4) as e: R=sum(e.map(part,[(i,L[i*6:i*6+6],1) for i in range(4)]),[])
        cv2.imwrite('w.png',np.vstack([np.hstack(R[k:k+8]) for k in (0,8,16)]))
    else:
        q=N//4
        with ProcessPoolExecutor(4) as e: print(sum(e.map(part,[(i,list(range(i*q,i*q+q)),0) for i in range(4)])))
        open('lw.txt','w').write(''.join(f"file 'seg/w{i}.mp4'\n" for i in range(4))); subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','lw.txt','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-map','0:v','-map','1:a','-shortest','-c:v','libx264','-crf','16','-maxrate','20M','-bufsize','40M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',OUT],check=True)
