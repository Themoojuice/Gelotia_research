import pickle,numpy as np,cv2,sys
sys.argv=['x']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):exec(open('sol2.py').read().split("A=dict(")[0])
# mosaic of late/upper region from sharp keyframes
import glob
f=lambda k:cv2.imread(f'kf/{k[0]}_{k[1]:05.1f}.jpg')
use=[k for k in nodes if k[0] in('161532','162117','162413','162441','162624','162852')]
x0,y0,x1,y1=-150,-1300,1750,3900;s=.55
Wd,Ht=int((x1-x0)*s),int((y1-y0)*s);C=np.zeros((Ht,Wd,3),np.uint8);sc=np.full((Ht,Wd),9e9,np.float32)
use.sort(key=lambda k:-np.hypot(*S[k][:2,0]))  # coarse first, fine on top
B=np.array([[s,0,-x0*s],[0,s,-y0*s],[0,0,1]])
import collections
for k in use:
    im=f(k)
    if im is None:continue
    if cv2.Laplacian(cv2.cvtColor(cv2.resize(im,(1024,576)),cv2.COLOR_BGR2GRAY),cv2.CV_64F).var()<120:continue
    M=B@S[k]
    im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA);M=M@np.diag([2,2,1.])
    m=np.zeros((720,1280),np.uint8);m[8:-8,8:-8]=255
    W=cv2.warpPerspective(im,M,(Wd,Ht),flags=cv2.INTER_AREA);mm=cv2.warpPerspective(m,M,(Wd,Ht))>250
    C[mm]=W[mm]
cv2.imwrite('mosaic.jpg',C);pickle.dump((B,S),open('mos.pkl','wb'));print(C.shape,len(use))
