import subprocess
R='/home/user/Testing/raah-content'; O='/tmp/claude-0/s/200256149982/scratchpad/edit'
REF='/tmp/claude-0/s/200256149982/scratchpad/up/u.mp4'
C={1:f'{R}/f1-clip1-raw.mp4',2:f'{R}/f1-clip2-raw.mp4',3:f'{R}/f1-clip3-raw.mp4'}
DARK="eq=brightness=-0.36:contrast=1.5:saturation=0.5"
# (out_start, out_end, clip, src_start, crop(w,h,x,y) or None, push, look)
S=[(0.00,0.67,1,0.00,(270,480,25,170),0.03,''),          # girl solo
   (0.67,1.67,1,0.00,(270,480,226,120),0.03,'dark'),     # man silhouette
   (1.67,2.23,1,1.00,(270,480,10,150),0.03,''),          # girl solo, hair
   (2.23,3.07,1,1.40,None,0.02,'dark'),                  # both dark, hood up
   (3.07,3.60,1,2.40,(270,480,200,60),0.03,''),          # man solo hood
   (3.60,4.73,1,2.92,(270,480,200,40),0.04,'flicker'),   # light off/on/off
   (4.73,5.33,3,0.00,None,0.02,''),                      # duo walk
   (5.33,5.93,3,0.60,(420,747,38,40),0.03,''),
   (5.93,7.10,3,1.20,(400,711,48,30),0.04,''),
   (7.10,7.87,3,2.40,(300,533,0,60),0.03,''),            # girl solo
   (7.87,8.43,1,3.20,(260,462,40,110),0.03,''),          # girl solo
   (8.43,9.03,3,3.20,(200,356,40,380),0.08,''),          # hoodie close-up white
   (9.03,10.20,3,2.00,(220,391,262,300),0.10,'lift'),        # hoodie close-up black
   (10.20,11.53,3,2.70,(300,533,196,20),0.04,''),        # man solo
   (11.53,12.13,2,1.70,None,0.02,''),                    # backs
   (12.13,13.30,2,2.20,(300,533,0,80),0.03,''),          # girl turning
   (13.30,14.07,2,3.37,(260,462,20,60),0.04,''),         # girl over shoulder
   (14.07,14.67,2,3.40,(280,498,216,40),0.03,''),        # man solo side
   (14.67,16.07,3,1.60,(440,782,28,40),0.03,''),         # duo
   (16.07,17.57,2,0.00,None,0.03,''),                    # duo front
   (17.57,20.04,3,2.56,(470,836,13,20),0.08,'end')]      # duo end
segs=[]
for i,(a,b,c,st,cr,z,lk) in enumerate(S):
    d=round(b-a,3); n=int(round(d*30)); srcd=min(d,4.04-st); sp=srcd/d
    f=[]
    if sp<0.999: f+=[f'setpts=PTS/{sp:.4f}',"minterpolate=fps=30:mi_mode=blend"]
    f.append('fps=30')
    f.append('crop=%d:%d:%d:%d'%cr if cr else 'crop=486:864:5:0')
    f.append('scale=1215:2160:flags=lanczos')
    f.append(f"zoompan=z='1+{z}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")
    f.append('unsharp=7:7:0.9,eq=contrast=1.07:saturation=0.97,vignette=PI/5')
    if lk=='dark': f.append(DARK)
    if lk=='flicker': f.append("eq=brightness='if(between(t,0.27,0.37),0,-0.36)':contrast='if(between(t,0.27,0.37),1,1.5)':eval=frame")
    if lk=='lift': f.append('eq=gamma=1.35:brightness=0.03')
    if lk=='end': f.append(f'fade=out:st={d-0.6}:d=0.6')
    out=f'{O}/u{i}.mp4'; segs.append(out)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(st),'-t',str(srcd),'-i',C[c],'-vf',','.join(f),'-frames:v',str(n),'-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],check=True)
open(f'{O}/list3.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
wm="drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf:text='RAAH':fontsize=300:fontcolor=white@0.14:x=(w-text_w)/2:y=(h-text_h)/2"
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{O}/list3.txt','-i',REF,
 '-filter_complex',f'[0:v]noise=alls=3:allf=t,{wm}[v]','-map','[v]','-map','1:a',
 '-c:v','libx264','-crf','18','-maxrate','14M','-bufsize','28M','-preset','slow','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart',f'{R}/RAAH_F1_reel_v2.mp4'],check=True)
print('ok')
