import re,html,urllib.parse,urllib.request,io,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read()
S=dict(black='raah-black-oversized-hoodie',coat='raah-camel-wool-long-coat',puff='raah-charcoal-puffer-bomber-jacket',knit='raah-black-cream-knit-sweater',green='raah-green-acid-wash-hoodie',burg='raah-burgundy-oversized-hoodie',rag='raah-stone-raglan-sweatshirt',lea='raah-glossy-faux-leather-jacket',cable='raah-off-white-cable-knit-sweater')
def one(k):
    s=S[k]; t=html.unescape(g('https://www.raahpk.com/product/'+s).decode('utf8','ignore')); st='InStock' in t; u=sorted({urllib.parse.unquote(m) for m in re.findall(r'url=([^&"\s]+)',t)}); u=[a for a in u if s in a or (k=='lea' and 'glossy' in a)]; f=[a for a in u if 'front' in a and 'brown' not in a or a.endswith('-1-p.webp')] or u
    im=cv2.cvtColor(np.array(Image.open(io.BytesIO(g('https://www.raahpk.com'+urllib.parse.quote(f[0])))).convert('RGB')),4); H,W=im.shape[:2]; F=im.astype(np.float32); y,x=np.mgrid[0:H,0:W].astype(np.float32); b=np.zeros((H,W),bool); b[:30]=b[-30:]=1; b[:,:14]=b[:,-14:]=1
    A=lambda s:np.stack([np.ones(s.sum()),x[s]/W,y[s]/H],1); al=np.ones((H,W),bool); bg=np.stack([(A(al)@np.linalg.lstsq(A(b),F[...,c][b],rcond=None)[0]).reshape(H,W) for c in range(3)],2); d=np.abs(F-bg).max(2); m0=cv2.morphologyEx((d>16).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); n,l,q,_=cv2.connectedComponentsWithStats(m0); m0=(l==1+np.argmax(q[1:,4])).astype(np.uint8)
    m=np.where(m0>0,3,2).astype(np.uint8); m[cv2.erode(m0,np.ones((25,25),np.uint8))>0]=1; m[cv2.dilate(m0,np.ones((15,15),np.uint8))==0]=0; cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); z=((m==1)|(m==3)).astype(np.uint8); n,l,q,_=cv2.connectedComponentsWithStats(z); z=(l==1+np.argmax(q[1:,4])).astype(np.uint8); i=1-z; n,l,q,_=cv2.connectedComponentsWithStats(i)
    for j in range(1,n):
        if q[j,4]<1500 or d[l==j].mean()>14: 
            if q[j,0]>0 and q[j,1]>0: z[l==j]=1
    z=(cv2.GaussianBlur(z.astype(np.float32),(0,0),3)>.52).astype(np.uint8); a=cv2.GaussianBlur(cv2.erode(z,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1); x0,y0,w,h=cv2.boundingRect(z); o=np.dstack([F,a*255])[y0:y0+h,x0:x0+w].astype(np.uint8); cv2.imwrite(k+'.png',o); return k,st,f[0].split('/')[-1],o.shape
with ThreadPoolExecutor(4) as e:
    for r in e.map(one,S): print(r)
r=[]
for k in S: o=cv2.imread(k+'.png',-1).astype(np.float32); a=o[...,3:]/255; c=o[...,:3]*a+np.float32([150,175,150])*(1-a); s=min(215/c.shape[1],300/c.shape[0]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=3); q=np.full((310,225,3),150,np.float32); q[:c.shape[0],:c.shape[1]]=c; r.append(q)
cv2.imwrite('sheet.png',np.hstack(r))
