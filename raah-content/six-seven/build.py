import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
D='/home/user/Testing/raah-content/six-seven/'; k=2; UP=200*k
im=np.array(Image.open(D+'photo.png').convert('RGB').resize((1080*k,1440*k),Image.LANCZOS)).astype(np.float32); H,W=im.shape[:2]
# more wall above the raised hand, built from the clean bricks on the left
src=im[8*k:8*k+UP,0:430*k]; top=np.hstack([src,src[:,::-1],src])[:,:W]; g=np.linspace(.55,1,UP)[:,None,None]; col=im[4*k:60*k].mean((0,2)); cs=cv2.GaussianBlur((col/np.maximum(top.mean((0,2)),1)).reshape(1,-1).astype(np.float32),(0,0),60*k)[0].clip(.6,1.6); top=top*cs[None,:,None]*g
o=np.vstack([top,im])[:H]; r=14*k; a=np.linspace(0,1,2*r)[:,None,None]; seam=o[UP-r:UP+r].copy(); o[UP-r:UP+r]=seam*(.75+.25*abs(2*a-1))+cv2.GaussianBlur(seam,(0,0),5)*(.25-.25*abs(2*a-1)); o=np.clip(o*1.04+2,0,255)
def txt(t,px,cx,base,rot):
    f=ImageFont.truetype('syncopate.ttf',px*k); f.set_variation_by_axes([900]); b=f.getbbox(t); i=Image.new('L',(b[2]-b[0]+80*k,b[3]-b[1]+80*k),0); ImageDraw.Draw(i).text((40*k-b[0],40*k-b[1]),t,255,font=f); i=i.rotate(rot,Image.BICUBIC,expand=True); m=np.zeros((H,W),np.float32); A=np.array(i)/255.; y=int(base*k-A.shape[0]+40*k); x=int(cx*k-A.shape[1]/2); y0=max(y,0);x0=max(x,0); m[y0:y+A.shape[0],x0:x+A.shape[1]]=A[y0-y:,x0-x:]; return m
Y=np.float32([255,206,92])
for m in (txt('2026',84,184,822,0),txt('7',190,955,284,0)):
    s=cv2.GaussianBlur(m,(0,0),12*k)[...,None]; o=o+Y*.10*s; o=o*(1-m[...,None])+Y*m[...,None]
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',40*k); i=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(i); x=62*k
for c in 'RAAH': d.text((x,1376*k),c,(245,245,245),font=f,anchor='lm'); x+=f.getlength(c)+11*k
i=i.resize((1080,1440),Image.LANCZOS); i.save(D+'RAAH_2026_7.png')
