import cv2,numpy as np,glob
fs=sorted(glob.glob('c4/*.jpg'));F=[cv2.imread(f) for f in fs]
s=cv2.SIFT_create(4000);ref=62;R=[]
def ft(f):
    k,d=s.detectAndCompute(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None);return np.float32([x.pt for x in k]),d
p0,d0=ft(F[ref])
H={}
for i,f in enumerate(F):
    p,d=ft(f);m=[a for a,b in cv2.BFMatcher().knnMatch(d,d0,k=2) if a.distance<.75*b.distance]
    if len(m)<30:continue
    M,q=cv2.findHomography(p[[x.queryIdx for x in m]],p0[[x.trainIdx for x in m]],cv2.RANSAC,3);H[i]=(M,int(q.sum()))
W=[(i,cv2.warpPerspective(F[i],H[i][0],(1450,1050))) for i in H]
import pickle;pickle.dump(W,open('c4.pkl','wb'));print(len(W),min(v[1] for v in H.values()))
T=[]
for i,o in W:
    if 58<=i<=81:
        g=cv2.resize(o[0:900,0:1300],(480,332),interpolation=cv2.INTER_AREA);cv2.putText(g,'%d  %.3f'%(i,18.3+i/30),(5,18),0,.55,(0,255,255),2);T.append(g)
while len(T)%4:T.append(T[0]*0)
cv2.imwrite('c4s.jpg',np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]))
