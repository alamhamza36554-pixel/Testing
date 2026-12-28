import cv2,numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); W,H,FPS,b=1080,1920,30,.476; fb=lambda q:round(q*b*FPS); OUT='/home/user/Testing/raah-content/RAAH_knitwear_reel_v2.mp4'
s0=open('reel.py').read(); exec(s0[s0.index('def word'):s0.index('y,x=np.mgrid')])
Y,X=np.mgrid[0:H,0:W].astype(np.float32); tag=word(30,.26); big=word(118,.24)
O=['cable','char','checker','cream','light','stripe']; MF={'cable':'model','light':'model'}
def rd(k): return cv2.cvtColor(cv2.imread(f'{k}-c2.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32)
def warp(k,sc=None,width=None,rot=0,foc=None,dst=(540,950)):
    im=rd(k); a=im[...,3:]/255; ys,xs=np.where(a[...,0]>.5); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); s=sc or width/(x1-x0); foc=foc or ((x0+x1)/2,(y0+y1)/2)
    M=cv2.getRotationMatrix2D((float(foc[0]),float(foc[1])),rot,s); M[:,2]+=[dst[0]-foc[0],dst[1]-foc[1]]; o=cv2.warpAffine(np.dstack([im[...,:3]*a,a]),M,(W,H),flags=cv2.INTER_CUBIC if s>.95 else cv2.INTER_AREA)
    al=np.clip(o[...,3:],0,1); return np.clip(o[...,:3],0,255),al
def relief(rgb,al,k):       # surface slope of the knit, so moving light really rakes over it
    g=cv2.cvtColor(rgb.astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32); h=cv2.GaussianBlur(g,(0,0),1.6)-cv2.GaussianBlur(g,(0,0),9); nx=cv2.Sobel(h,5,1,0)*k; ny=cv2.Sobel(h,5,0,1)*k; e=cv2.GaussianBlur(al[...,0],(0,0),20); return nx+cv2.Sobel(e,5,1,0)*9,ny+cv2.Sobel(e,5,0,1)*9
def band(u,ang,w): c,s=np.cos(ang),np.sin(ang); p=((X-W/2)*c+(Y-H/2)*s)/900; return np.exp(-((p-(u*2.6-1.3))/w)**2)
def light(rgb,al,N,u,ang,amb,key,w): nx,ny=N; B=band(u,ang,w); sl=np.clip(1-(nx*np.cos(ang)+ny*np.sin(ang))*.0055,.6,1.4); return rgb*((amb+key*B)*sl)[...,None]+(np.clip(sl-1.05,0,1)*B*20)[...,None]*al
def sharpen(r): return np.clip(r+.8*(r-cv2.GaussianBlur(r,(0,0),2)),0,255)
def model(k):
    im=cv2.cvtColor(cv2.imread(f'{k}-{MF.get(k,"v2")}.png'),4).astype(np.float32); top={'stripe':452}.get(k,405); h=1536-top; w=h*9/16; cx={'stripe':520}.get(k,500)
    q=cv2.warpAffine(im,np.float32([[H/h,0,-(cx-w/2)*H/h],[0,H/h,-top*H/h]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); q=sharpen(q); wb=np.median(im[60:300,40:220].reshape(-1,3),0); return np.clip(q*(wb.mean()/wb)*np.float32([1.0,.995,.985]),0,255)     # neutral grey set, true knit colours
# (first beat, last beat, kind, args)
S=[(0,2,'mac','cable',1.8,-10,(520,640)),(2,4,'mac','cream',1.8,12,(430,640))]+[(4+i,5+i,'mod',k) for i,k in enumerate(['cream','cable','char','checker','light','stripe'])]+[(10+i,11+i,'full',k,0) for i,k in enumerate(['checker','cream','cable','char','stripe','light'])]+\
  [(16,17,'mac','checker',1.8,9,(500,640)),(17,18,'mac','char',1.8,-9,(512,470)),(18,19,'mac','stripe',1.8,-8,(520,820)),(19,20,'mac','light',1.8,10,(500,640)),(20,22,'grid'),(22,24,'card')]
def finish(f,i,n,dark=False): f=over(f,tag,1560 if S[i][2]=='mod' else 150,.95,(20,20,20) if dark else (245,245,245)); r=np.random.default_rng(i*997+n); g=cv2.resize(r.normal(0,2.4,(H//2,W//2)).astype(np.float32),(W,H))[...,None]; return np.clip(f+g,0,255).astype(np.uint8)
def seg(a):
    i,prev=a; s=S[i]; n0,n1=fb(s[0]),fb(s[1]); L=n1-n0; k=s[2]; out=[]; fr=[int(L*.45)] if prev else range(L); vg=1-.45*np.clip(np.hypot((X-540)/1100,(Y-900)/1500),0,1)**2
    if k=='mac': rgb,al=warp(s[3],sc=s[4],rot=s[5],foc=s[6],dst=(540,930)); rgb=sharpen(rgb); N=relief(rgb,al,1.0)
    if k=='full': rgb,al=warp(s[3],width=900); N=relief(rgb,al,.9); sh=cv2.GaussianBlur(cv2.warpAffine(al[...,0],np.float32([[1,0,26],[0,1,40]]),(W,H)),(0,0),26); BG=(np.full((H,W),236,np.float32)*(1.0-.10*np.hypot((X-540)/1000,(Y-800)/1300))*(1-.42*sh)) if s[4] else (30+58*np.exp(-(np.hypot((X-540)/760,(Y-880)/950))**2))*(1-.45*sh)
    if k=='mod': rgb=model(s[3])
    if k=='grid':
        rgb=np.zeros((H,W,3),np.float32); al=np.zeros((H,W,1),np.float32)
        for q,d in zip(O,[(300,400),(780,400),(300,965),(780,965),(300,1530),(780,1530)]): r,a2=warp(q,width=400,dst=d); rgb=rgb*(1-a2)+r; al=np.maximum(al,a2)
        N=relief(rgb,al,.8)
    for n in fr:
        u=(n+.5)/L; ang=(.35,-.4,2.75,.6)[i%4]
        if k=='mac': am,ky=(.05,1.05) if i<2 else (.30,.74); f=light(rgb,al,N,u*.85+.08,ang,am,ky,.42 if i<2 else .6)+ (1-al)*10
        elif k=='full': f=(BG*(1 if s[4] else 1))[...,None]*(1-al)+(light(rgb,al,N,.15+.7*u,ang,.72,.27,.6) if not s[4] else light(rgb,al,N,.15+.7*u,ang,.86,.30,.55)); f=f*(1.30-.30*min(1,n/3))
        elif k=='mod': B=band(.2+.6*u,ang,.7); f=rgb*((.50+.55*B)*vg)[...,None]; f=f*(1.35-.35*min(1,n/3))
        elif k=='grid': f=light(rgb,al,N,.1+u*.9,.9,.30+.45*min(1,u*1.6),.45,.5)+(1-al)*12
        else: f=over(np.full((H,W,3),12,np.float32),big,940,1.0)
        if k=='card': r=np.clip(f,0,255).astype(np.uint8)
        else: r=finish(np.clip(f,0,255).astype(np.float32),i,n,dark=(k=='mac' and s[3] in('stripe',)))
        out.append(r)
    if prev: return out[0]
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'k{i:02d}.mp4'],stdin=subprocess.PIPE)
    for r in out: p.stdin.write(r.tobytes())
    p.stdin.close(); p.wait(); return L
if __name__=='__main__':
    pv=len(sys.argv)>1
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(seg,[(i,pv) for i in range(len(S))]))
    if pv: R=[cv2.resize(r,(290,516),interpolation=cv2.INTER_AREA) for r in R]; R+=[np.zeros_like(R[0])]*(-len(R)%7); Image.fromarray(np.vstack([np.hstack(R[j:j+7]) for j in range(0,len(R),7)])).save('prev2.jpg',quality=93); sys.exit()
    open('kl.txt','w').write(''.join(f"file 'k{i:02d}.mp4'\n" for i in range(len(S)))); subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','kl.txt','-i','knit_track2.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True); print('frames',sum(R))
