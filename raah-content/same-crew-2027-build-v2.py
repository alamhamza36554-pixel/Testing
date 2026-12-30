import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); W,H=1080,1920; OUT='/home/user/Testing/raah-content/RAAH_2027_same_crew_v2.mp4'
# file, start, frames, speed, src size, centre x (from,to), zoom (from,to), exposure, name
S=[('10451977',1.1,50,.8,(3840,2160),(.40,.46),(1.0,1.06),1.55,'road'),
   ('30181179',.35,36,.9,(1080,1906),(.5,.5),(1.02,1.10),1.25,'rain'),
   ('34940618',18.2,64,1.0,(1080,1920),(.5,.5),(1.03,1.09),1.30,'lahore'),
   ('10385868',21.5,44,.8,(4096,2160),(.44,.475),(1.10,1.16),1.25,'car'),
   ('7271350',6.0,80,.9,(2160,3840),(.5,.5),(1.26,1.36),1.15,'crew'),
   ('19732710',12.05,46,.75,(2160,3840),(.5,.5),(1.0,1.06),.95,'city'),
   (None,0,40,1,None,None,None,1,'end')]
Y,X=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.50*np.clip(np.hypot((X-540)/900,(Y-960)/1250),0,1)**2)[...,None]
def read(f,t,n,sp,sz):
    w,h=sz; s=1920/h if w/h<.6 else 1.0; vw,vh=(1080,1920) if w/h<.6 else (w//2,h//2) if False else (int(w*1920/h)//2*2,1920)
    p=subprocess.run(['ffmpeg','-loglevel','error','-threads','2','-ss',str(t),'-i',f+'.mp4','-vf',f'setpts=(PTS-STARTPTS)/{sp},fps=25,scale={vw}:{vh}:flags=lanczos','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,check=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,vh,vw,3); return [F[min(i,len(F)-1)] for i in range(n)]
def unprint(F):          # paint the lettering out of the black jacket, tracked frame by frame
    o=[]; g0=cv2.cvtColor(F[0],6); x0,y0,x1,y1=BOX; T=g0[y0:y1,x0:x1]; px,py=x0,y0
    for f in F:
        g=cv2.cvtColor(f,6); a,b=max(px-26,0),max(py-26,0); r=cv2.matchTemplate(g[b:b+T.shape[0]+52,a:a+T.shape[1]+52],T,cv2.TM_CCOEFF_NORMED); _,_,_,m=cv2.minMaxLoc(r); px,py=a+m[0],b+m[1]; T=g[py:py+T.shape[0],px:px+T.shape[1]].copy() if False else cv2.addWeighted(T,.6,g[py:py+T.shape[0],px:px+T.shape[1]],.4,0)
        q=f.copy(); Z=q[py:py+T.shape[0],px:px+T.shape[1]]; z=cv2.cvtColor(Z,6).astype(np.float32); base=np.percentile(z,35); m=(z>base+5).astype(np.uint8); m=cv2.dilate(m,np.ones((9,9),np.uint8)); e=np.zeros_like(m); e[5:-5,5:-5]=1; m*=e; p=cv2.inpaint(Z,m,9,cv2.INPAINT_TELEA).astype(np.float32); p=cv2.GaussianBlur(p,(0,0),5); k=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.5)[...,None]; q[py:py+T.shape[0],px:px+T.shape[1]]=(Z*(1-k)+p*k).astype(np.uint8); o.append(q)
    return o
BOX=(236,766,402,882)
def grade(f,ex):
    f=f.astype(np.float32)/255*ex; l=(f@np.float32([.11,.59,.30]))[...,None]; f=l+(f-l)*.88; t=np.clip(l*1.6,0,1); f=f*(np.float32([1.16,1.02,.90])*(1-t)+np.float32([.93,1.0,1.06])*t); f=np.clip(f,0,1.3); f=1-np.exp(-1.75*f); f=np.clip(f*1.10-.045,0,1); f=f*f*(3-2*f)*.45+f*.55
    q=cv2.resize(np.clip(f-.55,0,1),(W//4,H//4),interpolation=cv2.INTER_AREA); f=1-(1-f)*(1-np.clip(cv2.resize(cv2.GaussianBlur(q,(0,0),12),(W,H))*.8,0,1)); return f+.012*np.float32([1.2,1.0,.85])
def cool(f): f=f.astype(np.float32); l=(f@np.float32([.11,.59,.30]))[...,None]; return np.clip((l+(f-l)*.50)*np.float32([1.10,1.0,.95]),0,255)
def card(n):
    i=Image.new('L',(W,H),0); d=ImageDraw.Draw(i); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf',150); d.text((540,930),'2027.',255,font=f,anchor='mm'); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',38); x=540-(sum(f.getlength(c) for c in 'RAAH')+42)/2
    for c in 'RAAH': d.text((x,1690),c,255,font=f,anchor='lm'); x+=f.getlength(c)+14
    a=np.array(i).astype(np.float32)[...,None]/255; u=np.clip((n-3)/10,0,1); return np.repeat(.012+a*.93*u,3,2)
def seg(a):
    i,pv=a; f,t,n,sp,sz,cx,z,ex,nm=S[i]; out=[]
    if f:
        F=read(f,t,n,sp,sz)
        if nm=='crew': F=unprint(F)
    for j in range(n):
        if not f: g=card(j)
        else:
            u=j/max(n-1,1); h,w=F[j].shape[:2]; zz=z[0]+(z[1]-z[0])*u; c=(cx[0]+(cx[1]-cx[0])*u)*w; cy={'crew':h*.475}.get(nm,h/2); M=np.float32([[zz,0,540-c*zz],[0,zz,960-cy*zz]]); g=cv2.warpAffine(F[j],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); g=grade(cool(g) if nm in('crew','lahore','city') else g,ex)*VG
            if i==0: g=g*min(1,j/14)
            if nm=='city': g=g*np.clip((n-j)/9,0,1)
        r=np.random.default_rng(i*999+j); gr=cv2.resize(r.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H))[...,None]; out.append(np.clip((g+gr*.013*(1 if f else .4))*255,0,255).astype(np.uint8))
    if pv: return np.hstack([cv2.resize(out[k],(230,409),interpolation=cv2.INTER_AREA) for k in (int(n*.35),int(n*.85))])
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'seg/{i}.mp4'],stdin=subprocess.PIPE)
    for q in out: p.stdin.write(q.tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=='__main__':
    pv=len(sys.argv)>1
    with ProcessPoolExecutor(3) as e: R=list(e.map(seg,[(i,pv) for i in range(len(S))]))
    if pv: R+=[np.zeros_like(R[0])]; cv2.imwrite('pv.png',np.vstack([np.hstack(R[:4]),np.hstack(R[4:])])); sys.exit()
    open('l.txt','w').write(''.join(f"file 'seg/{i}.mp4'\n" for i in range(len(S)))); subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','l.txt','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-map','0:v','-map','1:a','-shortest','-c:v','libx264','-crf','17','-maxrate','18M','-bufsize','36M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',OUT],check=True); print('sec',sum(R)/25)
