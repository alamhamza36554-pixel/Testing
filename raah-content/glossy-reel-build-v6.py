import subprocess
R='/home/user/Testing/raah-content'; O='/tmp/claude-0/s/200256149982/scratchpad/edit'; SI='/tmp/claude-0/s/200256149982/scratchpad/site'
REF='/tmp/claude-0/s/200256149982/scratchpad/reel3/r.mp4'
V={'cut':f'{R}/glossy-clip1-cut.mp4','st':f'{O}/../fix/clip2_fixed.avi'}
I={'logo':f'{SI}/logo-card.png','pk':f'{SI}/p-black.png','pr':f'{SI}/p-brown.png','mc':f'{SI}/m-collar.png','mp':f'{SI}/m-pocket.png','bd':f'{SI}/f-black.png','rd':f'{SI}/f-brown.png','bt':f'{SI}/glossy-zip-close.png'}
# (start,end,src,src_start,crop(w,h,x,y) on 720x1280 or None,push)
S=[(0.00,1.03,'st',0.00,None,0),
   (1.03,1.90,'logo',0,None,0),
   (1.90,3.07,'cut',0.50,None,0),   # blade cutting
   (3.07,3.87,'logo',0,None,0),
   (3.87,5.13,'st',2.60,None,0),    # different part of the stitching
   (5.13,6.00,'logo',0,None,0),
   (6.00,7.00,'cut',2.90,None,0),   # later part, blade leaving
   (7.00,7.89,'logo',0,None,0),
   (7.89,8.96,'pk',0,None,0),
   (8.96,10.08,'pr',0,None,0),
   (10.08,11.04,'bd',0,None,0),
   (11.04,12.20,'rd',0,None,0)]
wm="drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf:text='RAAH':fontsize=300:fontcolor=white@0.12:x=(w-text_w)/2:y=(h-text_h)/2"
segs=[]
for i,(a,b,src,st,cr,z) in enumerate(S):
    n=int(round(b*30))-int(round(a*30)); d=n/30
    if src in I:
        inp=['-loop','1','-framerate','30','-t',str(d+0.2),'-i',I[src]]; f=['scale=1080:1920']
    else:
        inp=['-ss',str(st),'-t',str(d+0.1),'-i',V[src]]
        f=['fps=30',f'tpad=stop_mode=clone:stop_duration=0.3']
        f.append('crop=%d:%d:%d:%d'%cr if cr else 'null')
        f+=['scale=1080:1920:flags=lanczos','unsharp=5:5:0.5']
    if z: f.append(f"scale=1215:2160,zoompan=z='1+{z}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")
    if src!='logo': f+=['eq=contrast=1.05:saturation=1.02','vignette=PI/6',wm]
    out=f'{O}/n{i}.mp4'; segs.append(out)
    subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-vf',','.join(f),'-frames:v',str(n),'-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],check=True)
open(f'{O}/nlist.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{O}/nlist.txt','-i',REF,
 '-filter_complex','[0:v]noise=alls=2:allf=t[v]','-map','[v]','-map','1:a',
 '-c:v','libx264','-crf','18','-maxrate','14M','-bufsize','28M','-preset','slow','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{R}/RAAH_glossy_leather_making_of_v6.mp4'],check=True)
print('ok')
