import sys,subprocess,numpy as np,cv2
from PIL import Image
from rembg import new_session,remove
# name, file, start, source seconds shown over 42 output frames
SH={'a':('m.mp4',0.05,1.68),'b':('w.mp4',0.04,1.36),'c':('m.mp4',14.75,1.68),'d':('m.mp4',7.55,1.68),'e':('w.mp4',2.44,.62),'f':('m.mp4',18.30,1.68),'g':('m.mp4',4.25,1.68),'h':('m.mp4',30.35,1.68)}
s=new_session('u2net_human_seg'); N=43
for k in sys.argv[1:]:
    f,t,d=SH[k]; sp=d/(N/25); vf=f'setpts=(PTS-STARTPTS)/{sp:.4f},'+('minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1' if sp<.9 else 'fps=25')+',scale=720:1280'
    p=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',f,'-vf',vf,'-t',str(N/25+.4),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE).stdout; F=np.frombuffer(p,np.uint8).reshape(-1,1280,720,3)[:N]; A=[]
    for x in F:
        m=np.array(remove(cv2.cvtColor(x,4),session=s,only_mask=True)).astype(np.float32)/255; b=(m>.5).astype(np.uint8); n,l,q,_=cv2.connectedComponentsWithStats(b); b=(l==1+np.argmax(q[1:,4])).astype(np.uint8) if n>1 else b
        g=cv2.GaussianBlur(x,(0,0),.7).astype(np.float32); lum=g.mean(2); sat=g[...,2]-g[...,0]; bg=np.median(lum[:120]); dark=np.clip((bg*.74-lum)/(bg*.34),0,1); skin=np.clip((sat-22)/22,0,1)*np.clip(m*1.3,0,1)
        core=cv2.erode(b,np.ones((25,25),np.uint8)); near=cv2.dilate(b,np.ones((31,31),np.uint8)); a=np.maximum(np.maximum(dark,skin)*near,core); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5))); A.append((cv2.GaussianBlur(a,(0,0),.8)*255).astype(np.uint8))
    np.savez(f'mt/{k}.npz',F=F,A=np.array(A)); print(k,len(F),flush=True)
