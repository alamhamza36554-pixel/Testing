import subprocess,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
D='/tmp/claude-0/s/200256149982/scratchpad/'; OUT='/home/user/Testing/raah-content/RAAH_black_hoodie_reel.mp4'
src=open(D+'acid/reel.py').read(); W,H=1080,1920; exec(src[src.index('def logo'):src.index('# --- concrete')])
def png(w,y,al,bg,fn):
    l=logo(w); a=np.zeros((H,W),np.float32); x=(W-w)//2; a[y:y+l.shape[0],x:x+w]=l
    im=Image.new('RGBA',(W,H),(245,245,245,0)); im.putalpha(Image.fromarray((a*al*255).astype(np.uint8)))
    if bg: b=Image.new('RGBA',(W,H),(10,10,10,255)); b.alpha_composite(im); im=b
    im.save(fn)
png(150,135,.85,False,'wm.png'); png(420,880,1,True,'card.png')
S=[(0,1.0,'a',21.35,.6),(1.0,1.25,'b',3.45),(1.25,1.5,'a',17.7),(1.5,1.75,'b',4.12),(1.75,1.9333,'a',19.6),(1.9333,2.0,None,0),
 (2.0,3.5,'a',6.52,.5),(3.5,5.0,'b',.03),(5.0,6.5,'a',14.75),(6.5,7.0,'b',1.54,.8),(7.0,7.5,'b',1.98,.85),(7.5,8.0,'b',2.45),(8.0,9.5,'a',2.2),
 (9.5,10.0,'b',2.74,.7),(10.0,10.5,'b',3.88),(10.5,13.0,'a',30.75),(13.0,14.0,'card',0)]
G={'a':"curves=all='0/0.005 0.04/0.05 0.10/0.115 0.25/0.26 0.55/0.50 0.8/0.68 1/0.92',eq=saturation=0.98",'b':"eq=gamma=1.15:contrast=1.03:saturation=0.95,colorbalance=rs=0.02:gs=-0.015:rm=-0.01:gm=-0.01:bm=0.03"}
def seg(i):
    a,b,s,t=S[i][:4]; sp=S[i][4] if len(S[i])>4 else 1; n=round(b*30)-round(a*30); o=f'n{i:02d}.mp4'; enc=['-frames:v',str(n),'-an','-c:v','libx264','-crf','14','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-r','30',o]
    if s is None: inp=['-f','lavfi','-i','color=c=0x0a0a0a:s=1080x1920:r=30']; f=[]
    elif s=='card': inp=['-loop','1','-framerate','30','-i','card.png']; f=[]
    else:
        inp=['-ss',str(t),'-i',s+'.mp4','-i','wm.png']; low=',eq=brightness=-0.10:gamma=0.8' if b<=2.0 else ''
        f=['-filter_complex',f"[0:v]setpts=(PTS-STARTPTS)/{sp},fps=30,hqdn3d=1.5:1.5:3:3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.55,{G[s]}{low},vignette=PI/7,noise=alls=3:allf=t,tpad=stop_mode=clone:stop_duration=0.3[v];[v][1:v]overlay=0:0"]
    subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,*f,*enc],check=True); return n
with ThreadPoolExecutor(3) as ex: print(sum(ex.map(seg,range(len(S)))),'frames')
open('l.txt','w').write(''.join(f"file 'n{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','l.txt','-i','raah_track.wav','-map','0:v','-map','1:a','-t','14','-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','28M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
