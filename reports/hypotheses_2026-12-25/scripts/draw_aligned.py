import cv2,numpy as np,json,sys
F=json.load(open(sys.argv[1]));R=json.load(open(sys.argv[2]));ang=float(sys.argv[3]);z=float(sys.argv[4]);cx,cy=map(float,sys.argv[5:7]);keys=sys.argv[8:]
S=400;a=np.radians(-ang);c,s=np.cos(a),np.sin(a)
off=np.array([[1,0,S/2],[0,1,S/2],[0,0,1.]])@np.array([[z*c,-z*s,0],[z*s,z*c,0],[0,0,1.]])@np.array([[1,0,-cx],[0,1,-cy],[0,0,1.]])
T=[]
for k in keys:
    im=cv2.imread(F[k]);q=1200/max(im.shape[:2]);A=off@np.array(R[k][0])@np.diag([q,q,1]);fl=cv2.INTER_AREA if np.hypot(A[0,0],A[1,0])<1 else cv2.INTER_CUBIC
    # pre-shrink to avoid aliasing
    m=np.hypot(A[0,0],A[1,0])
    if m<.6: im=cv2.resize(im,None,fx=m,fy=m,interpolation=cv2.INTER_AREA);A=A@np.diag([1/m,1/m,1])
    W=cv2.warpPerspective(im,A,(S,S),flags=cv2.INTER_LINEAR)
    for g in (100,200,300): cv2.line(W,(g,0),(g,S),(0,150,0),1);cv2.line(W,(0,g),(S,g),(0,150,0),1)
    cv2.putText(W,k,(4,S-8),0,.65,(0,0,0),4);cv2.putText(W,k,(4,S-8),0,.65,(0,255,255),2);T.append(W)
while len(T)%5:T.append(T[0]*0)
cv2.imwrite(sys.argv[7],np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]),[1,90])
