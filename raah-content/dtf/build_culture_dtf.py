import numpy as np,cv2,os,itertools,sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image
OUT='/home/user/Testing/raah-content/dtf/'; COL=(232,218,204)
f=TTFont('/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf'); gs=f.getGlyphSet(); CAP=729
def glyph(ch):
    p=RecordingPen(); gs[ch].draw(p); b=BoundsPen(gs); gs[ch].draw(b); return p.value,(b.bounds[0]+b.bounds[2])/2
G=[glyph(c) for c in 'CULTURE']
WX=1.0
def place(cap,R,step):          # units: photo pixels, T centred on 0,0 baseline
    s=cap/CAP; out=[]
    for i,(v,cx) in enumerate(G):
        a=np.radians((i-3)*step); c,sn=np.cos(a),np.sin(a)
        def T(q): x=(q[0]-cx)*s*WX; y=-q[1]*s; return (R*sn+x*c-y*sn, R*(1-c)+x*sn+y*c)
        out.append([(op,[T(q) for q in pts]) for op,pts in v])
    return out
def polys(g):
    r=[];cur=[]
    for op,p in g:
        if op=='moveTo': cur=[p[0]]
        elif op=='lineTo': cur.append(p[0])
        elif op=='curveTo':
            a=np.array(cur[-1]); b,c,d=map(np.array,p)
            cur+= [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d) for t in np.linspace(0,1,60)[1:]]
        else: r.append(np.array(cur))
    return r
def raster(L,k,ox,oy,w,h,ss=4):
    m=np.zeros((h*ss,w*ss),np.uint8)
    for g in L: cv2.fillPoly(m,[np.round(((q-[ox,oy])*k*ss)*16).astype(np.int32) for q in polys(g)],255,cv2.LINE_8,4)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)
im=cv2.imread('i0.png'); ref=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[535:620,395:765]; ref=cv2.resize(ref,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC)>110
best=(0,); rb=cv2.GaussianBlur(ref.astype(np.float32),(0,0),3)
def score(v):
    global WX
    cap,R,sp,WX,dx,dy=v; m=cv2.GaussianBlur((raster(place(cap,R,np.degrees(sp/R)),3,395-dx,535-dy,1110,255,1)>127).astype(np.float32),(0,0),3)
    return float((m*rb).sum()/np.sqrt((m*m).sum()*(rb*rb).sum()))
v=[28,512,51.5,1.05,575,575]; q=score(v); st=[1,40,1,.05,1,1]
for it in range(7):
    for i in range(6):
        for sg in (1,-1):
            while True:
                u=list(v); u[i]+=sg*st[i]; z=score(u)
                if z>q+1e-6: v,q=u,z
                else: break
    st=[x*.6 for x in st]
WX=1.06; v[0]=27.2; r=(raster(place(v[0],v[1],np.degrees(v[2]/v[1])),3,395-v[4],535-v[5],1110,255,1)>127)
best=(round(q,4),v[0],v[1],np.degrees(v[2]/v[1]),WX,round((r&ref).sum()/(r|ref).sum(),3))
cv2.imwrite('ov.png',np.dstack([ref*255,r*255,ref*255]).astype(np.uint8))
print('fit',best)
L=place(*best[1:4]); A=np.concatenate([q for g in L for q in polys(g)]); lo,hi=A.min(0),A.max(0); IN=12.0; W=round(IN*600); k=W/(hi-lo)[0]; H=int(np.ceil((hi-lo)[1]*k))
a=np.where(raster(L,k,lo[0],lo[1],W,H)>127,255,0).astype(np.uint8)
o=np.dstack([np.full((H,W),c,np.uint8) for c in COL]+[a]); n=OUT+'RAAH_CULTURE_hoodie_L_12in_600dpi.png'; P=Image.fromarray(o); P.save(n,dpi=(600,600)); print(P.size,'inches',W/600,round(H/600,2),'bbox',P.getchannel('A').getbbox(),'cap in',round(best[1]*k/600,2))
hi_in=(hi-lo)[1]*k/600; d=''
for g in L:
    for op,p in g:
        q=' '.join(f'{(x-lo[0])*k/600:.4f},{(y-lo[1])*k/600:.4f}' for x,y in p); d+={'moveTo':'M','lineTo':'L','curveTo':'C','closePath':'Z','endPath':'Z'}[op]+q+' '
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="12in" height="{hi_in:.4f}in" viewBox="0 0 12 {hi_in:.4f}"><path fill="#E8DACC" fill-rule="evenodd" d="{d}"/></svg>'; open('v.svg','w').write(svg); open('h.txt','w').write(f'{hi_in:.4f}')
b=Image.new('RGB',(1500,960),(17,17,17)); b.paste(Image.open('i0.png').crop((330,500,830,640)).resize((1500,420),3),(0,0)); q=P.resize((1360,round(1360*H/W)),Image.LANCZOS); b.paste(q,(70,560),q); b.save('prev.png')
