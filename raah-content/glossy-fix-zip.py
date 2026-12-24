import cv2, numpy as np
cap=cv2.VideoCapture('/home/user/Testing/raah-content/glossy-clip2-stitch.mp4')
F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
N=len(F); fps=cap.get(cv2.CAP_PROP_FPS) or 24
K0={'L':[(0,925),(60,822),(120,737),(180,692),(250,652),(330,625),(375,612)],'R':[(470,572),(540,542),(600,522)]}
K1={'L':[(0,940),(60,832),(120,735),(200,672),(280,636),(330,620),(375,606)],'R':[(470,580),(540,552),(620,532)]}
def interp(k,xs): p=np.array(k,float); return np.interp(xs,p[:,0],p[:,1])
R={'L':np.arange(0,372,4),'R':np.arange(470,601,4)}
curves={s:np.zeros((N,len(R[s]))) for s in R}
for i,f in enumerate(F):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(float)
    hf=cv2.GaussianBlur(np.abs(g-cv2.GaussianBlur(g,(0,0),3)),(9,9),0)
    a=min(max((i/fps-0.2)/3.6,0),1)
    for s,xs in R.items():
        guess=(1-a)*interp(K0[s],xs)+a*interp(K1[s],xs)
        off=[]
        for x,y in zip(xs,guess):
            y=int(y); col=hf[y-22:y+23, max(x-3,0):x+4].mean(1); off.append(np.argmax(col)-22)
        med=np.median(off)
        curves[s][i]=guess+med
# temporal smoothing
for s in curves:
    c=curves[s]; sm=c.copy()
    for i in range(N): sm[i]=np.median(c[max(i-4,0):i+5],axis=0)
    curves[s]=sm
out=[]
for i,f in enumerate(F):
    mask=np.zeros(f.shape[:2],np.uint8); lines=[]
    for s,xs in R.items():
        pts=np.stack([xs,curves[s][i]],1).astype(np.int32)
        cv2.polylines(mask,[pts],False,255,34)
        lines.append(pts)
    # keep presser foot, needle and fingers
    cy=int(curves['L'][i][-1])
    cv2.ellipse(mask,(420,cy-22),(62,34),-20,0,360,0,-1)
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    skin=((hsv[:,:,0]<20)&(hsv[:,:,1]>60)&(hsv[:,:,2]>110)).astype(np.uint8)*255
    mask[cv2.dilate(skin,np.ones((5,5),np.uint8))>0]=0
    # fill with leather taken from just below the zipper
    shifted=cv2.warpAffine(f,np.float32([[1,0,0],[0,1,-40]]),(f.shape[1],f.shape[0]),borderMode=cv2.BORDER_REPLICATE)
    fill=cv2.inpaint(f,mask,9,cv2.INPAINT_TELEA)
    tex=shifted.astype(float)-cv2.GaussianBlur(shifted,(0,0),4)
    fill=np.clip(fill.astype(float)+tex*0.5*(np.abs(tex)<18),0,255)
    soft=cv2.GaussianBlur(mask,(0,0),2).astype(float)[...,None]/255
    r=f*(1-soft)+fill*soft
    # stitched seam line in place of the zipper
    st=np.zeros(mask.shape,np.uint8); sh=np.zeros(mask.shape,np.uint8)
    for pts in lines:
        cv2.polylines(sh,[pts],False,255,3,cv2.LINE_AA)
        x=pts[:,0]; y=pts[:,1]
        d=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]
        phase=(i*3)%14
        t=np.arange(-14+phase,d[-1],14)
        for a0 in t:
            u=np.clip([a0,a0+8],0,d[-1])
            p=[(int(np.interp(v,d,x)),int(np.interp(v,d,y))+9) for v in u]
            if p[0]!=p[1]: cv2.line(st,p[0],p[1],255,2,cv2.LINE_AA)
    keep=(mask>0).astype(float)
    keepd=cv2.dilate((mask>0).astype(np.uint8),np.ones((9,9),np.uint8)).astype(float)
    a1=(sh/255.0*keepd)[...,None]*0.7; a2=(st/255.0*keepd)[...,None]*0.55
    r=r*(1-a1)+np.array([12,12,12])*a1
    r=r*(1-a2)+np.array([150,150,150])*a2
    out.append(np.clip(r,0,255).astype(np.uint8))
w=cv2.VideoWriter('clip2_fixed.avi',cv2.VideoWriter_fourcc(*'FFV1'),fps,(720,1280))
for f in out: w.write(f)
w.release()
cv2.imwrite('prev2.jpg',np.hstack([cv2.resize(out[k],(480,853)) for k in (5,48,N-5)]))
print(N,fps)
