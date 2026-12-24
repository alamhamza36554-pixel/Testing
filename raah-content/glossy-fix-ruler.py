import cv2, numpy as np
cap=cv2.VideoCapture('/home/user/Testing/raah-content/glossy-clip1-cut.mp4')
F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
poly=np.array([(0,728),(66,746),(300,686),(445,648),(600,608),(720,568),(720,668),(520,706),(300,758),(110,814),(70,842),(0,838)],np.int32)
ref=cv2.cvtColor(F[-5],cv2.COLOR_BGR2GRAY)
out=[]
for i in range(len(F)-7,len(F)):
    f=F[i]
    # follow small camera drift relative to the frame the mask was drawn on
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    (dx,dy),_=cv2.phaseCorrelate(ref.astype(np.float32),g.astype(np.float32))
    mask=np.zeros(g.shape,np.uint8); cv2.fillPoly(mask,[poly+np.array([int(round(dx)),int(round(dy))])],255)
    mask=cv2.dilate(mask,np.ones((7,7),np.uint8))
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    skin=((hsv[:,:,0]<22)&(hsv[:,:,1]>70)&(hsv[:,:,2]>90)&(np.arange(1280)[:,None]<672)).astype(np.uint8)*255
    skin=cv2.morphologyEx(skin,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8))
    for c,ax in [((434,640),(32,34)),((539,628),(33,34)),((610,606),(32,34))]:
        cv2.ellipse(skin,(c[0]+int(round(dx)),c[1]+int(round(dy))),ax,0,0,360,255,-1)
    mask[skin>0]=0
    lea=cv2.warpAffine(f,np.float32([[1,0,0],[0,1,-72]]),(720,1280),borderMode=cv2.BORDER_REPLICATE)
    # if the sampled pixel is still ruler, sample further down
    lea2=cv2.warpAffine(f,np.float32([[1,0,0],[0,1,-110]]),(720,1280),borderMode=cv2.BORDER_REPLICATE)
    bad=cv2.warpAffine(mask,np.float32([[1,0,0],[0,1,-72]]),(720,1280))>0
    lea[bad]=lea2[bad]
    soft=cv2.GaussianBlur(mask,(0,0),1.6).astype(float)[...,None]/255
    out.append(np.clip(f*(1-soft)+lea*soft,0,255).astype(np.uint8))
w=cv2.VideoWriter('clip1_fixed.avi',cv2.VideoWriter_fourcc(*'FFV1'),24,(720,1280))
for f in out: w.write(f)
w.release()
cv2.imwrite('prev1.jpg',np.hstack([cv2.resize(out[k],(540,960)) for k in (0,3,6)]))
