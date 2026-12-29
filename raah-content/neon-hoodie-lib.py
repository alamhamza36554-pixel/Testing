import cv2,numpy as np,subprocess
W,H,FPS,B=1080,1920,25,12
SRC={'a':('7687798.mp4',2732,1440,24),'b':('6208374.mp4',4096,2160,25)}
def raw(s,t0,n,sp,cx0,cx1,h=1.0,y0=0.0,ar=W/H):
    f,w,hh,fr=SRC[s]; ch=int(hh*h)//2*2; cw=int(ch*ar)//2*2; lo=min(cx0,cx1)*w-cw/2; hi=max(cx0,cx1)*w+cw/2; X=int(np.clip(lo-60,0,w))//2*2; R=int(np.clip(hi+60,0,w))//2*2; Y=int(y0*hh)//2*2; vw=R-X
    base=25/24 if fr==24 else 1.0
    p=subprocess.run(['ffmpeg','-loglevel','error','-threads','2','-ss',f'{t0}','-i',f,'-vf',f'setpts=(PTS-STARTPTS)/{sp*base},fps=25,crop={vw}:{ch}:{X}:{Y}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,check=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,ch,vw,3); F=[F[min(i,len(F)-1)] for i in range(n)]; return F,X,cw,ch
def clip(s,t0,n,sp,cx0,cx1,h=1.0,y0=0.0,z0=1.0,z1=1.04,size=(W,H)):
    F,X,cw,ch=raw(s,t0,n,sp,cx0,cx1,h,y0,size[0]/size[1]); w=SRC[s][1]; o=[]
    for i,f in enumerate(F):
        u=i/max(n-1,1); u2=u*u*(3-2*u); c=(cx0+(cx1-cx0)*u2)*w-X; z=(z0+(z1-z0)*u)*size[0]/cw; M=np.float32([[z,0,size[0]/2-c*z],[0,z,size[1]/2-ch/2*z]]); g=cv2.warpAffine(f,M,size,flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); o.append(g)
    return o
