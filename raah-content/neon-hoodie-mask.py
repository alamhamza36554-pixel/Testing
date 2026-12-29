from lib import *; import numpy as np
from rembg import new_session,remove
import sys
s=new_session('u2net_human_seg'); k,args=sys.argv[1],eval(sys.argv[2]); F=clip(*args[0],**args[1]); M=[]
for f in F: a=remove(cv2.cvtColor(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA),4),session=s,only_mask=True); M.append(np.array(a))
np.save(f'mask_{k}.npy',np.array(M)); cv2.imwrite(f'mk_{k}.png',np.hstack([np.hstack([cv2.resize(F[i],(270,480)),cv2.cvtColor(cv2.resize(M[i],(270,480)),8)]) for i in (0,len(F)//2,len(F)-1)]))
