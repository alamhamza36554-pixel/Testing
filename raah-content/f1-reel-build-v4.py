import subprocess
R='/home/user/Testing/raah-content'; O='/tmp/claude-0/s/200256149982/scratchpad/edit'
REF='/tmp/claude-0/s/200256149982/scratchpad/up2/w.mp4'
C={1:f'{R}/f1-clip1-raw.mp4',2:f'{R}/f1-clip2-raw.mp4',3:f'{R}/f1-clip3-raw.mp4','img':f'{R}/f1-couple-frame.png'}
LOW="curves=all='0/0 0.35/0.07 0.7/0.25 1/0.55'"
# (start,end,src,src_start,crop,push,look)
B=[0,1.04,2.04,2.95,3.85,4.78,5.69,6.62,7.52,7.99,8.45,9.36,10.29,12.12,13.49,14.40,15.33,16.23,20.04]
P=[(1,0.00,None,0.03,'low'),                    # intro low light, light on at drop
   (1,1.00,(270,480,10,150),0.03,''),           # girl solo, hair
   (1,1.40,(300,533,180,60),0.03,''),           # man solo hood up
   (1,2.30,(260,462,210,40),0.04,''),           # man hood close
   (1,3.00,(260,462,30,120),0.03,''),           # girl solo looking
   (3,0.00,None,0.02,''),                       # walk in wide
   (3,0.91,(420,747,38,40),0.02,''),            # walk in closer
   (3,1.84,(380,676,58,30),0.03,''),            # walk in medium
   ('img',0,(480,853,253,700),0.05,''),         # white hoodie close
   ('img',0,(480,853,724,800),0.05,'lift'),     # black hoodie close
   (3,2.74,(300,533,0,60),0.03,''),             # girl solo
   (3,2.74,(300,533,196,20),0.03,''),           # man solo (eyes ok)
   (2,0.60,(470,836,13,20),0.02,''),            # turn around ONCE
   (2,2.43,(300,533,0,80),0.03,''),             # girl over shoulder
   (2,3.10,(280,498,216,40),0.03,''),           # man side glance
   ('img',0,(1000,1778,220,860),0.04,'lift'),   # both hoodies, no faces
   (1,3.20,None,0.03,''),                       # duo wide
   (3,2.74,(470,836,13,20),0.08,'end')]         # duo end + hold
S=[(B[i],B[i+1])+p for i,p in enumerate(P)]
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
    out=f'{O}/w{i}.mp4'; segs.append(out)
    subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-vf',','.join(f),'-frames:v',str(n),'-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],check=True)
open(f'{O}/list5.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
wm="drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf:text='RAAH':fontsize=300:fontcolor=white@0.14:x=(w-text_w)/2:y=(h-text_h)/2"
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{O}/list5.txt','-i',REF,
 '-filter_complex',f'[0:v]noise=alls=3:allf=t,{wm}[v]','-map','[v]','-map','1:a',
 '-c:v','libx264','-crf','18','-maxrate','14M','-bufsize','28M','-preset','slow','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart',f'{R}/RAAH_F1_reel_v4.mp4'],check=True)
print('ok')
