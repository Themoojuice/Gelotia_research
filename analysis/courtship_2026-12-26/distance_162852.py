import cv2,numpy as np
c=cv2.VideoCapture('p162852.mp4'); fps=c.get(5); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
print(fps,len(F))
s=cv2.SIFT_create(4000); 
def kd(i): return s.detectAndCompute(cv2.cvtColor(F[i],cv2.COLOR_BGR2GRAY),None)
def H(i,j):
    a,b=K[i],K[j]
    if a[1] is None or b[1] is None: return None,0
    m=[p[0] for p in cv2.BFMatcher().knnMatch(a[1],b[1],k=2) if len(p)==2 and p[0].distance<.72*p[1].distance]
    if len(m)<8: return None,len(m)
    M,inl=cv2.estimateAffinePartial2D(np.float32([a[0][x.queryIdx].pt for x in m]),np.float32([b[0][x.trainIdx].pt for x in m]),ransacReprojThreshold=4)
    return (np.vstack([M,[0,0,1]]) if M is not None else None),int(inl.sum()) if inl is not None else 0
idx=list(range(int(11.5*fps),int(17.5*fps),4)); K={i:kd(i) for i in idx}
sh=[]
T={idx[0]:np.eye(3)}
for n in range(1,len(idx)):
    best=None
    for k in range(1,5):
        if n-k<0 or idx[n-k] not in T: continue
        M,q=H(idx[n],idx[n-k])
        if M is not None and (best is None or q>best[1]): best=(T[idx[n-k]]@M,q,k)
    if best and best[1]>=12: T[idx[n]]=best[0]; print(round(idx[n]/fps,2),best[1:],np.round(np.hypot(best[0][0,0],best[0][1,0]),2),np.round(best[0][:2,2]))
    else: print(round(idx[n]/fps,2),'FAIL',best and best[1])
for i in (idx[0],idx[len(idx)//2],idx[-1]): cv2.imwrite(f'dd_{i/fps:.2f}.jpg',F[i])
W=np.zeros((1600,2600,3),np.uint8); O=np.array([[.6,0,1000],[0,.6,600],[0,0,1]],float)
for i in idx:
    if i in T:
        w=cv2.warpPerspective(F[i],O@T[i],(2600,1600)); g=w.sum(2)>0; W[g]=w[g]
cv2.imwrite('mosaic.jpg',W)
