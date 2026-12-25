import cv2,numpy as np
from PIL import Image
for c in ['green','brown']:
    im=np.array(Image.open(f'{c}-front.webp').convert('RGB')).astype(np.uint8); H,W=im.shape[:2]
    bg=np.median(np.concatenate([im[:20].reshape(-1,3),im[-20:].reshape(-1,3)]),0)
    d=np.abs(im.astype(int)-bg).max(2); m=(d>38).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); k=max(cs,key=cv2.contourArea)
    f=np.zeros_like(m); cv2.drawContours(f,[k],-1,1,-1)
    # keep true gaps between sleeve and body (large background-coloured holes)
    hole=((f==1)&(d<18)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(hole)
    for i in range(1,n):
        if s[i,4]>1500: f[l==i]=0
    f=cv2.erode(f,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(f.astype(np.float32),(0,0),1.0)
    Image.fromarray(np.dstack([im,(a*255).astype(np.uint8)])).save(f'{c}-cut.png'); np.save(f'{c}-k.npy',k[:,0]); print(c,im.shape,bg,cv2.boundingRect(k))
g=Image.open('green-cut.png'); b=Image.new('RGB',g.size,(255,0,255)); b.paste(g,(0,0),g)
from PIL import ImageDraw
dr=ImageDraw.Draw(b)
for x in range(0,W,100): dr.line([(x,0),(x,H)],fill=(255,255,255)); dr.text((x+2,2),str(x),fill='white')
for y in range(0,H,100): dr.line([(0,y),(W,y)],fill=(255,255,255)); dr.text((2,y+2),str(y),fill='white')
b.save('grid.png')
