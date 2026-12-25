import cv2,numpy as np
from PIL import Image,ImageDraw
OUT='/home/user/Testing/raah-content/dtf/'
import os; os.makedirs(OUT,exist_ok=True)
RED=(236,28,30); X0,Y0,W,H=70,82,1877,463
P=[ [('M',70,545),('L',427,188),('C',503,112,592,82,692,82),('L',1616,82),('L',1448,250),('L',722,250),('C',662,250,612,268,568,312),('L',335,545)],
    [('M',384,545),('L',587,342),('C',629,300,674,284,742,284),('L',1412,284),('L',1253,443),('L',756,443),('C',728,443,714,451,699,466),('L',620,545)],
    [('M',1207,545),('L',1670,82),('L',1947,82),('L',1484,545)],
    # TM mark
    [('M',1610,488),('L',1650,488),('L',1650,497),('L',1635,497),('L',1635,543),('L',1625,543),('L',1625,497),('L',1610,497)],
    [('M',1660,488),('L',1671,488),('L',1686,520),('L',1701,488),('L',1712,488),('L',1712,543),('L',1702,543),('L',1702,508),('L',1690,534),('L',1682,534),('L',1670,508),('L',1670,543),('L',1660,543)] ]
def flat(p):
    o=[]
    for s in p:
        if s[0]!='C': o.append(s[1:])
        else:
            a=np.array(o[-1],float); b,c,d=[np.array(s[i:i+2],float) for i in (1,3,5)]
            for t in np.linspace(0,1,200)[1:]: o.append(tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d))
    return o
def mask(w):
    k=4*w/W; m=Image.new('L',(4*w,round(H*k)),0); d=ImageDraw.Draw(m)
    for p in P: d.polygon([((x-X0)*k,(y-Y0)*k) for x,y in flat(p)],fill=255)
    return m.resize((w,round(H*w/W)),Image.BOX)
# fidelity against the product photo
z=cv2.imread('z.png').astype(int); ref=(z[...,2]-z[...,1])>110
t=np.zeros(ref.shape,bool); mm=np.array(mask(W))>127; t[Y0:Y0+mm.shape[0],X0:X0+W]=mm[:,:]
print('match IoU',round((ref&t).sum()/(ref|t).sum(),4))
IN=float(os.environ['INCH']); w=round(IN*600); a=mask(w).point(lambda v:255 if v>127 else 0)
n=OUT+f'RAAH_F1_hoodie_M_{IN:g}in_600dpi.png'
im=Image.new('RGBA',a.size,RED+(0,)); im.putalpha(a); im.save(n,dpi=(600,600)); print(im.size,[round(v/600,2) for v in im.size])
def path(p): return ' '.join(s[0]+' '.join(f'{v-(X0 if i%2==0 else Y0)}' for i,v in enumerate(s[1:])) for s in p)+' Z'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{IN}in" height="{IN*H/W:.4f}in" viewBox="0 0 {W} {H}"><path fill="#EC1C1E" d="{" ".join(path(p) for p in P)}"/></svg>'
open(OUT+f'RAAH_F1_hoodie_M_{IN:g}in_vector.svg','w').write(svg)
b=Image.new('RGB',im.size,(20,20,20)); b.paste(im,(0,0),im)
c=Image.new('RGB',(1600,1180),(20,20,20)); q=b.resize((1500,round(1500*H/W)),Image.LANCZOS); c.paste(q,(50,40))
c.paste(b.crop((w-1750,im.height-700,w-150,im.height)),(0,470)); c.save(OUT+'preview.png')
