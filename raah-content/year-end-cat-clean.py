import cv2,numpy as np
r=[]
for k in ['black','coat','puff','knit','green','burg','rag','lea']:
    o=cv2.imread(k+'.png',-1); H,W=o.shape[:2]; c=o[...,:3].astype(np.float32); s=cv2.GaussianBlur(c,(0,0),1.2); y,x=np.mgrid[0:H,0:W]; L=s.mean(2); rb=s[...,2]-s[...,0]; ch=s.max(2)-s.min(2)
    zn=((x>W*.14)&(x<W*.22))|((x>W*.78)&(x<W*.87)); zn=(zn&(y>H*.5)) if k in('lea','puff') else np.ones_like(zn)
    m=(zn&(L>188)&(ch<9)&(rb<4.5)&(o[...,3]>20)&(y>H*.30)&((x<W*.33)|(x>W*.67))).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,3),np.uint8)); n,l,q,_=cv2.connectedComponentsWithStats(m); z=np.zeros_like(m)
    for i in range(1,n):
        if q[i,4]>45: z[l==i]=1
    z=cv2.dilate(z,np.ones((7,7),np.uint8)); a=o[...,3].astype(np.float32)*(1-cv2.GaussianBlur(z.astype(np.float32),(0,0),.9)); o[...,3]=np.where(z>0,0,a).astype(np.uint8); cv2.imwrite(k+'-c.png',o)
    A=o[...,3:]/255; v=c*A+np.float32([90,45,60])*(1-A); f=min(300/W,400/H); v=cv2.resize(v.astype(np.float32),None,fx=f,fy=f,interpolation=3); p=np.full((400,300,3),60,np.float32); p[:v.shape[0],:v.shape[1]]=v; r.append(p)
cv2.imwrite('clean.png',np.hstack(r))
