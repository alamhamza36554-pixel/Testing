import subprocess, os
R='/home/user/Testing/raah-content'; O='/tmp/claude-0/s/200256149982/scratchpad/edit'
C={1:f'{R}/f1-clip1-raw.mp4',2:f'{R}/f1-clip2-raw.mp4',3:f'{R}/f1-clip3-raw.mp4'}
# source 496x864. crop=(w,h,x,y) in source px (None=full); zoom=push amount over segment; flash=white flash in
S=[ # clip, start, dur, crop, zoom, flash, silhouette
 (1,0.0,1.4,None,0.04,False,True),
 (1,1.4,1.2,None,0.03,True,False),
 (1,2.6,1.2,(300,522,190,40),0.05,False,False),   # man hood close
 (2,0.6,1.8,None,0.03,True,False),                 # turn
 (2,2.4,1.2,(320,557,0,60),0.05,False,False),      # girl over shoulder close
 (3,0.0,1.6,None,0.03,True,False),                 # walk in
 (3,2.0,0.9,(250,435,20,330),0.06,False,False),    # white F1 logo close
 (1,3.2,0.8,(280,487,200,60),0.05,True,False),     # man close
 (2,3.1,0.9,None,0.04,False,False),
 (3,2.3,1.7,None,0.06,True,False),                 # ending
]
segs=[]
for i,(c,st,d,cr,z,fl,sil) in enumerate(S):
    f=[]
    if cr: f.append('fps=30'); f.append('crop=%d:%d:%d:%d'%cr)
    else: f.append('crop=486:864:5:0')
    f.insert(0,'fps=30')
    f.append('scale=1215:2160:flags=lanczos')
    n=int(d*30)
    f.append(f"zoompan=z='1+{z}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30")
    f.append('unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.05')
    if sil: f.append("eq=brightness='-0.55+0.55*min(max((t-0.5)/0.6,0),1)':contrast='1.6-0.54*min(max((t-0.5)/0.6,0),1)':eval=frame")
    if fl: f.append('fade=in:st=0:d=0.18:color=white')
    if i==len(S)-1: f.append(f'fade=out:st={d-0.5}:d=0.5')
    out=f'{O}/s{i}.mp4'; segs.append(out)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(st),'-t',str(d),'-i',C[c],'-vf',','.join(f),'-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-r','30',out],check=True)
open(f'{O}/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
wm="drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf:text='RAAH':fontsize=300:fontcolor=white@0.16:x=(w-text_w)/2:y=(h-text_h)/2"
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{O}/list.txt','-vf',f'noise=alls=3:allf=t,{wm}','-c:v','libx264','-crf','18','-maxrate','14M','-bufsize','28M','-preset','slow','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-movflags','+faststart',f'{R}/RAAH_F1_reel_draft_nosound.mp4'],check=True)
print('ok')
