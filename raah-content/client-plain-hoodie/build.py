import cv2,numpy as np,os
from PIL import Image
OUT='/home/user/Testing/raah-content/client-plain-hoodie/'; os.makedirs(OUT,exist_ok=True); T=np.float32([148,187,230])
R=[]
for n,o in (('raah-beige-oversized-hoodie-1-p','front'),('raah-beige-oversized-hoodie-2','back')):
    f=np.array(Image.open(n+'.png').convert('RGB')).astype(np.float32); h,w=f.shape[:2]; ch=cv2.GaussianBlur(f[...,0]-f[...,2],(0,0),1.2); m=(ch>13).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)); N,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8); k=max(cv2.findContours(m,0,1)[0],key=cv2.contourArea); g=np.zeros_like(m); cv2.drawContours(g,[k],-1,1,-1); g=(cv2.GaussianBlur(g.astype(np.float32),(0,0),5)>.52).astype(np.uint8); g=cv2.erode(g,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(g.astype(np.float32),(0,0),1.0)[...,None]
    L=f@np.float32([.3,.59,.11]); ref=np.median(L[int(h*.38):int(h*.5),int(w*.35):int(w*.65)]); q=np.clip(L/ref,0,1.12); lab=((L<95)&(f.max(2)-f.min(2)<45)&(np.arange(h)[:,None]<h*.33)).astype(np.float32); lab=cv2.GaussianBlur(cv2.dilate(lab,np.ones((3,3))),(0,0),.8)[...,None]     # neck label keeps its own black
    c=T*(q[...,None]**np.float32([1.32,1.10,.92])); c=np.clip(c,0,255); hood=c*(1-lab)+f*lab
    sh=cv2.GaussianBlur(cv2.warpAffine(g.astype(np.float32),np.float32([[1,0,8],[0,1,12]]),(w,h)),(0,0),14)[...,None]; b=255*(1-.13*sh); r=np.clip(b*(1-a)+hood*a,0,255).astype(np.uint8)
    y,x=np.where(g>0); cy,cx=(y.min()+y.max())//2,(x.min()+x.max())//2; S=1500/h; r=cv2.resize(r,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); cy,cx=int(cy*S),int(cx*S); C=np.full((1500,1200,3),255,np.uint8); M=np.float32([[1,0,600-cx],[0,1,750-cy]]); C=cv2.warpAffine(r,M,(1200,1500),borderValue=(255,255,255)); Image.fromarray(C).save(f'{OUT}RAAH-plain-sky-blue-hoodie-{o}.png'); R.append(C)
Image.fromarray(np.hstack(R)).resize((1600,1000)).save('prev.png')
