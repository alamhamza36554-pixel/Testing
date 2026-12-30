import sys,cv2,numpy as np
from PIL import Image
from rembg import new_session,remove
s=new_session('isnet-general-use')
for n in sys.argv[1:]:
    im=Image.open(n+'.webp').convert('RGB'); a=np.array(remove(im,session=s,only_mask=True,post_process_mask=False)).astype(np.float32)/255; c=np.array(im).astype(np.float32); H,W=a.shape
    b=np.median(np.concatenate([c[:60].reshape(-1,3),c[:H//3,:40].reshape(-1,3),c[:H//3,-40:].reshape(-1,3)]),0); a=np.clip((a-.12)/.76,0,1); k=np.clip(a,.15,1)[...,None]; f=np.where((a[...,None]>.02)&(a[...,None]<.98),np.clip((c-b*(1-k))/k,0,255),c)
    cc=cv2.data.haarcascades if hasattr(cv2,'data') else ''; 
    cv2.imwrite(n+'_cut.png',np.dstack([f[...,::-1],a*255]).astype(np.uint8))
    # face size from skin-coloured run at the widest head row
    m=a>.5; ys=np.where(m.any(1))[0][0]; sk=(c[...,0]-c[...,2]>28)&m; r=[(sk[y].sum()) for y in range(ys,ys+int(H*.2))]; print(n,(W,H),'top',ys,'facew',int(np.percentile(r,90)),flush=True)
