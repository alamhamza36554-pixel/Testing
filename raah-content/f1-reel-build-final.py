import subprocess
R='/home/user/Testing/raah-content'; O='/tmp/claude-0/s/200256149982/scratchpad/edit'
REF='/tmp/claude-0/s/200256149982/scratchpad/reel2/reel.mp4'
C={1:f'{R}/f1-clip1-raw.mp4',2:f'{R}/f1-clip2-raw.mp4',3:f'{R}/f1-clip3-raw.mp4'}
W=None
B=[0,1.67,2.83,4.13,5.34,6.50,7.87,9.03,10.19,10.96,11.54,12.12,12.70,13.28,14.47,15.51,18.2]
# (clip, src_start, crop, push, punch, extra)
S=[(1,0.0,W,0.05,False,'sil'),
   (3,0.0,W,0.03,False,'flash'),
   (1,1.4,(330,587,166,30),0.04,False,''),
   (2,0.6,W,0.03,False,''),
   (3,1.6,(300,533,0,80),0.04,False,''),
   (2,2.4,(380,676,0,50),0.05,False,''),
   (1,2.6,(300,533,190,40),0.04,False,''),
   (3,2.0,(250,444,20,330),0.05,False,''),
   (2,1.4,W,0.03,True,''),
   (1,1.0,(300,533,0,60),0.03,True,''),
   (3,2.5,(250,444,246,250),0.04,True,''),
   (2,3.2,(380,676,0,50),0.03,True,''),
   (1,3.4,(290,516,195,40),0.04,True,''),
   (3,1.2,(440,782,28,40),0.03,False,''),
   (2,2.8,(420,747,0,40),0.04,False,''),
   (3,2.4,(470,836,13,20),0.07,False,'end')]
segs=[]
for i,(c,st,cr,z,pu,ex) in enumerate(S):
    d=round(B[i+1]-B[i],3); n=int(round(d*30))
    srcd=min(d,4.0-st); speed=srcd/d
    f=[f'setpts=PTS/{speed:.4f}' if speed<0.999 else 'null','fps=30']
    f.append('crop=%d:%d:%d:%d'%cr if cr else 'crop=486:864:5:0')
    f.append('scale=1215:2160:flags=lanczos')
    zexpr=f"1+{z}*on/{n}"+("+0.07*max(0,1-on/5)" if pu else "")
    f.append(f"zoompan=z='{zexpr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")
    f.append('unsharp=5:5:0.6,eq=contrast=1.07:saturation=1.03,vignette=PI/5')
    if ex=='sil': f.append("eq=brightness='-0.6+0.6*min(max((t-0.75)/0.45,0),1)':contrast='1.7-0.63*min(max((t-0.75)/0.45,0),1)':eval=frame")
    if ex=='flash': f.append('fade=in:st=0:d=0.12:color=white')
    if ex=='end': f.append(f'fade=out:st={d-0.7}:d=0.7')
    out=f'{O}/t{i}.mp4'; segs.append(out)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(st),'-t',str(srcd),'-i',C[c],'-vf',','.join(f),'-frames:v',str(n),'-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],check=True)
open(f'{O}/list2.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
wm="drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf:text='RAAH':fontsize=300:fontcolor=white@0.14:x=(w-text_w)/2:y=(h-text_h)/2"
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{O}/list2.txt','-i',REF,
 '-filter_complex',f'[0:v]noise=alls=3:allf=t,{wm}[v];[1:a]atrim=0:18.2,afade=t=out:st=17.5:d=0.7[a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-maxrate','14M','-bufsize','28M','-preset','slow','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{R}/RAAH_F1_reel_final.mp4'],check=True)
print('ok')
