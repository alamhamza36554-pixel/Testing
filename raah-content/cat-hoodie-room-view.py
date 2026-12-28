import json,urllib.request,cv2,numpy as np,os
from concurrent.futures import ThreadPoolExecutor
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'texture-fetch/1.0'}),timeout=60).read()
def get(k):
    f=json.loads(g('https://api.polyhaven.com/files/'+k)); open(k+'.jpg','wb').write(g(f['tonemapped']['url'])); e=cv2.imread(k+'.jpg'); e=cv2.resize(e,(8192,4096),interpolation=cv2.INTER_AREA) if e.shape[1]>8192 else e; cv2.imwrite(k+'.jpg',e); return k
def view(e,yaw,pitch,fov,W,H):
    f=H/2/np.tan(np.radians(fov/2)); x,y=np.meshgrid(np.arange(W)-W/2,np.arange(H)-H/2); d=np.stack([x,y,np.full_like(x,f)],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True); p=np.radians(pitch); q=np.radians(yaw)
    Y=d[...,1]*np.cos(p)-d[...,2]*np.sin(p); Z=d[...,1]*np.sin(p)+d[...,2]*np.cos(p); X=d[...,0]*np.cos(q)+Z*np.sin(q); Z2=-d[...,0]*np.sin(q)+Z*np.cos(q); h,w=e.shape[:2]
    return cv2.remap(e,((np.arctan2(X,Z2)/(2*np.pi)+.5)*w%w).astype(np.float32),((np.arcsin(np.clip(Y,-1,1))/np.pi+.5)*h).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
if __name__=='__main__':
    K=['brown_photostudio_02','brown_photostudio_04']
    with ThreadPoolExecutor(2) as e: list(e.map(get,K))
    R=[]
    for k in K:
        e=cv2.imread(k+'.jpg'); r=[]
        for yaw in range(-180,180,36): i=view(e,yaw,-6,88,225,400); cv2.putText(i,str(yaw),(5,20),0,.6,(0,0,255),2); r.append(i)
        R.append(np.hstack(r))
    cv2.imwrite('views.png',np.vstack(R))
