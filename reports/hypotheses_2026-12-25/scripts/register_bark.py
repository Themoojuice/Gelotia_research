import cv2,numpy as np,collections,json,sys
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
F=json.load(open(sys.argv[1]));REF=sys.argv[2];OUT=sys.argv[3]
def feat(k):
    im=cv2.imread(F[k]);z=1200/max(im.shape[:2]);im=cv2.resize(im,None,fx=z,fy=z,interpolation=3);cv2.imwrite(f'c/S_{k}.png',im)
    return k,cv2.SIFT_create(3500,contrastThreshold=.012).detectAndCompute(cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(im,6)),None)
ex=ThreadPoolExecutor(2);D=dict(ex.map(feat,F));K=list(D)
def pr(t):
    a,c=t;m=[x for x,y in cv2.BFMatcher().knnMatch(D[a][1],D[c][1],k=2) if x.distance<.77*y.distance]
    if len(m)<9: return
    A=np.float32([D[a][0][x.queryIdx].pt for x in m]);B=np.float32([D[c][0][x.trainIdx].pt for x in m]);M,q=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=8,maxIters=4000)
    if M is None: return
    n=int(q.sum());z=np.hypot(M[0,0],M[1,0]);p=A[q.ravel()>0]
    if n>=11 and .25<z<4 and min(p.std(0))>45: return a,c,n,np.vstack([M,[0,0,1]])   # inliers must be spread over the frame
E=[x for x in ex.map(pr,[(a,c) for i,a in enumerate(K) for c in K[i+1:]]) if x]
adj=collections.defaultdict(list)
for a,c,n,M in E: adj[a].append((n,c,M));adj[c].append((n,a,np.linalg.inv(M)))
r=REF;T={r:(np.eye(3),0,None)}
while 1:
    q=[(n,u,v,M) for u in T for n,v,M in adj[u] if v not in T]
    if not q: break
    n,u,v,M=max(q,key=lambda x:x[0]);T[v]=(T[u][0]@np.linalg.inv(M),n,u)
for k in sorted(T): M,n,u=T[k];print(k,'via',u,n,'rot %.0f sc %.2f'%(np.degrees(np.arctan2(M[1,0],M[0,0])),np.hypot(M[0,0],M[1,0])))
print('unlinked',[k for k in K if k not in T])
json.dump({k:(v[0].tolist(),v[1],v[2]) for k,v in T.items()},open(OUT,'w'))
