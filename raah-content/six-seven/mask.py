import numpy as np,cv2
from PIL import Image
from rembg import new_session,remove
im=Image.open('/home/user/Testing/raah-content/six-seven/photo.png').convert('RGB'); m=remove(im,session=new_session('u2net_human_seg'),only_mask=True); m.save('mask.png')
a=np.array(im.resize((1080,1440))); b=np.array(m.resize((1080,1440)))
def g(x0,y0,x1,y1,s):
    c=a[y0:y1,x0:x1].copy(); c=np.clip((c/255.)**.55*255,0,255).astype(np.uint8); c=cv2.resize(c,None,fx=s,fy=s)
    for X in range((x0//50+1)*50,x1,50): cv2.line(c,(int((X-x0)*s),0),(int((X-x0)*s),c.shape[0]),(255,0,0),1); cv2.putText(c,str(X),(int((X-x0)*s)+2,12),0,.4,(255,255,0),1)
    for Y in range((y0//50+1)*50,y1,50): cv2.line(c,(0,int((Y-y0)*s)),(c.shape[1],int((Y-y0)*s)),(255,0,0),1); cv2.putText(c,str(Y),(2,int((Y-y0)*s)-2),0,.4,(255,255,0),1)
    return c
A=g(0,600,480,980,2.0); B=g(700,60,1080,720,1.15); M=cv2.cvtColor(cv2.resize(b,(570,760)),8); h=max(A.shape[0],B.shape[0],760); o=np.zeros((h,A.shape[1]+B.shape[1]+590,3),np.uint8); o[:A.shape[0],:A.shape[1]]=A; o[:B.shape[0],A.shape[1]+10:A.shape[1]+10+B.shape[1]]=B; o[:760,-570:]=M; Image.fromarray(o).save('arms.png')
