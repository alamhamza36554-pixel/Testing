import subprocess
R='/home/user/Testing/raah-content'; O='/tmp/claude-0/s/200256149982/scratchpad/edit'
REF='/tmp/claude-0/s/200256149982/scratchpad/up/u.mp4'
C={1:f'{R}/f1-clip1-raw.mp4',2:f'{R}/f1-clip2-raw.mp4',3:f'{R}/f1-clip3-raw.mp4','img':f'{R}/f1-couple-frame.png'}
LOW="curves=all='0/0 0.35/0.07 0.7/0.25 1/0.55'"
# (start,end,src,src_start,crop,push,look)
S=[(0.00,0.67,1,0.00,(270,480,25,170),0.03,''),        # girl solo
   (0.67,1.67,1,0.00,(270,480,226,120),0.03,'low'),    # man solo, low light
   (1.67,2.23,1,1.00,(270,480,10,150),0.02,''),        # girl hair
   (2.23,3.07,1,1.56,None,0.02,'low'),                 # both, low light, hood up
   (3.07,4.73,1,2.40,(270,480,200,60),0.05,''),        # man hood, one continuous shot
   (4.73,5.33,3,0.00,None,0.02,''),                    # walk in (continuous time, 3 framings)
   (5.33,5.93,3,0.60,(420,747,38,40),0.02,''),
   (5.93,7.10,3,1.20,(380,676,58,30),0.03,''),
   (7.10,8.43,1,2.40,(260,462,30,120),0.03,''),        # girl solo looking at camera
   (8.43,9.03,'img',0,(480,853,253,700),0.07,''),      # white hoodie close-up (HD)
   (9.03,10.20,'img',0,(480,853,724,800),0.08,'lift'),     # black hoodie close-up (HD)
   (10.20,12.13,2,0.80,(470,836,13,20),0.02,''),       # turn around ONCE
   (12.13,13.30,2,2.73,(300,533,0,80),0.03,''),        # girl over shoulder (continues the turn)
   (13.30,14.67,'img',0,(620,1102,640,300),0.05,''),   # man portrait (HD)
   (14.67,16.07,'img',0,(1300,2311,70,120),0.04,''),   # duo full (HD)
   (16.07,20.04,3,2.37,(470,836,13,20),0.10,'end')]    # walk-in end + hold
segs=[]
for i,(a,b,c,st,cr,z,lk) in enumerate(S):
    d=round(b-a,3); n=int(round(d*30))
    f=[]
    if c=='img':
        inp=['-loop','1','-framerate','30','-t',str(d+0.2),'-i',C[c]]
        f+=['crop=%d:%d:%d:%d'%cr,'scale=1215:2160:flags=lanczos']
    else:
        srcd=min(d,4.04-st); inp=['-ss',str(st),'-t',str(srcd),'-i',C[c]]
        f.append('fps=30')
        f.append(f'tpad=stop_mode=clone:stop_duration={d-srcd+0.15:.2f}')
        f.append('crop=%d:%d:%d:%d'%cr if cr else 'crop=486:864:5:0')
        f+=['scale=1215:2160:flags=lanczos','unsharp=7:7:0.8']
    f.append(f"zoompan=z='1+{z}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")
    f.append('eq=contrast=1.06:saturation=0.97,vignette=PI/5')
    if lk=='low': f.append(LOW)
    if lk=='lift': f.append('eq=gamma=1.3:brightness=0.02')
    if lk=='end': f.append(f'fade=out:st={d-0.8}:d=0.8')
    out=f'{O}/v{i}.mp4'; segs.append(out)
    subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-vf',','.join(f),'-frames:v',str(n),'-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],check=True)
open(f'{O}/list4.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
wm="drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf:text='RAAH':fontsize=300:fontcolor=white@0.14:x=(w-text_w)/2:y=(h-text_h)/2"
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{O}/list4.txt','-i',REF,
 '-filter_complex',f'[0:v]noise=alls=3:allf=t,{wm}[v]','-map','[v]','-map','1:a',
 '-c:v','libx264','-crf','18','-maxrate','14M','-bufsize','28M','-preset','slow','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart',f'{R}/RAAH_F1_reel_v3.mp4'],check=True)
print('ok')
