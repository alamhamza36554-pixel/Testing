import subprocess
U='/mnt/user-data/uploads'; C='/root/.claude/uploads/ad7013e9-08e5-572d-a9bc-11f76070e445'
O='/tmp/claude-0/s/200256149982/scratchpad/edit'; R='/home/user/Testing/raah-content'
REF='/tmp/claude-0/s/200256149982/scratchpad/reel3/r.mp4'; LOGO='/tmp/claude-0/s/200256149982/scratchpad/site/logo-card.png'
juki=U+'/77279cf5-e9ef-4bdd-bd37-16224e32d935/5759060-uhd_2160_3840_30fps.mp4'
sew=U+'/2313e106-16d0-4e9f-8ff5-074932c271a7/5759073-uhd_3840_2160_30fps.mp4'
cut=C+'/bb119f7a-5815282-hd_1920_1080_25fps.mp4'
m1=U+'/74103100-dc1c-420d-bd57-4532aad83719/14882991_2160_3840_30fps.mp4'
m2=C+'/7042fb5e-14883021_2160_3840_30fps.mp4'
# (start,end,source,source_start,horizontal centre of the 9:16 window)
walk=C+'/d8252cd2-14882967_2160_3840_30fps.mp4'
S=[(0.00,1.02,juki,2.0,0.5),(1.02,1.92,None,0,0),(1.92,2.96,cut,2.2,0.5),(2.96,3.90,None,0,0),
   (3.90,4.93,juki,15.0,0.5),(4.93,5.88,None,0,0),(5.88,8.29,m2,4.4,0.5),(8.29,10.70,m1,6.9,0.5),(10.70,13.11,walk,10.6,0.5)]
wm="drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-Black.otf:text='RAAH':fontsize=300:fontcolor=white@0.12:x=(w-text_w)/2:y=(h-text_h)/2"
segs=[]
for i,(a,b,src,st,cx) in enumerate(S):
    n=int(round(b*30))-int(round(a*30)); d=n/30
    if src is None:
        inp=['-loop','1','-framerate','30','-t',str(d+0.2),'-i',LOGO]; f='scale=1080:1920'
    else:
        inp=['-ss',str(st),'-t',str(d+0.3),'-i',src]
        f=(f"fps=30,crop='min(iw,ih*9/16)':ih:'(iw-ow)*0.5+(iw*({cx}-0.5))':0,scale=1080:1920:flags=lanczos,"
           f"tpad=stop_mode=clone:stop_duration=0.3,eq=contrast=1.04,{wm}")
    if src==cut:
        f=("fps=30,split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.08[bg];"
           f"[b]crop=1440:1080:300:0,scale=1080:810:flags=lanczos[fg];[bg][fg]overlay=0:555,eq=contrast=1.04,{wm}")
    out=f'{O}/w{i}.mp4'; segs.append(out)
    subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-vf',f,'-frames:v',str(n),'-an','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',out],check=True)
open(O+'/wlist.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',O+'/wlist.txt','-i',REF,'-filter_complex',
 '[1:a]asplit=4[p][q][r][t];[p]atrim=0:5.88,asetpts=PTS-STARTPTS,afade=t=out:st=5.85:d=0.03[x];[q]atrim=9.78:12.19,asetpts=PTS-STARTPTS,afade=t=in:d=0.03[y];[r]atrim=9.78:12.19,asetpts=PTS-STARTPTS,afade=t=in:d=0.03[z];[t]atrim=9.78:12.19,asetpts=PTS-STARTPTS,afade=t=in:d=0.03[w];[x][y][z][w]concat=n=4:v=0:a=1[a]','-map','0:v','-map','[a]',
 '-c:v','libx264','-crf','19','-maxrate','14M','-bufsize','28M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',R+'/RAAH_leather_reel_real_v6.mp4'],check=True)
print('ok')
