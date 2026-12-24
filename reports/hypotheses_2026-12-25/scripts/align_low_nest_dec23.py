import cv2,numpy as np,json
s=cv2.SIFT_create(9000);cl=cv2.createCLAHE(3,(8,8))
F=json.load(open('/tmp/v/LX.json'))
P={'11 Dec 18:47':'/tmp/v/'+F['20261211_184758'],'19 Dec 15:11':'/tmp/v/'+F['20261219_151144'],'22 Dec 19:07':'/tmp/v/z/lx_20261222_190721_14.jpg','23 Dec 10:32':'/tmp/v/z/lx_20261223_103201_56.jpg','23 Dec 17:53':'/tmp/v/z/lx_20261223_175321_20.5.jpg'}
D={}
for k,p in P.items():
    x=cv2.imread(p);q=1280/max(x.shape[:2])
    if q<1:x=cv2.resize(x,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
    D[k]=(x,s.detectAndCompute(cl.apply(cv2.cvtColor(x,6)),None))
def m(a,b):
    M=cv2.BFMatcher().knnMatch(D[b][1][1],D[a][1][1],k=2);G=[u for u,v in M if u.distance<.75*v.distance]
    if len(G)<5:return 0,None
    H,k=cv2.estimateAffinePartial2D(np.float32([D[b][1][0][u.queryIdx].pt for u in G]),np.float32([D[a][1][0][u.trainIdx].pt for u in G]),ransacReprojThreshold=6,maxIters=5000)
    return int(k.sum()),np.vstack([H,[0,0,1]])
ref='23 Dec 17:53';R={ref:(np.eye(3),0,None)}
while len(R)<len(D):
    n,H,a,b=max(((*m(a,b),a,b) for a in R for b in D if b not in R),key=lambda t:t[0]);R[b]=(R[a][0]@H,n,a);print(b,'->',a,n,round(np.hypot(H[0,0],H[1,0]),2))
z=1.5;cx,cy=640,330;S=640;A0=np.array([[z,0,S/2-z*cx],[0,z,S/2-z*cy],[0,0,1.]])
T=[]
for k in P:
    W=cv2.warpPerspective(D[k][0],A0@R[k][0],(S,S))
    for g in (160,320,480):cv2.line(W,(g,0),(g,S),(0,150,0),1);cv2.line(W,(0,g),(S,g),(0,150,0),1)
    cv2.putText(W,k,(6,S-10),0,.8,(0,0,0),5);cv2.putText(W,k,(6,S-10),0,.8,(0,255,255),2);T.append(W)
T.append(T[0]*0)
cv2.imwrite('/tmp/v/c/fig_newsheet.jpg',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]),[1,90])
json.dump({k:[v[0].tolist(),v[1],v[2]] for k,v in R.items()},open('/tmp/v/regNEW.json','w'))
