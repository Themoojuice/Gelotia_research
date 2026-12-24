import cv2,numpy as np,csv,sys
fn=sys.argv[1];t0=float(sys.argv[2]);t1=float(sys.argv[3]);P=np.float32(eval(sys.argv[4])).reshape(-1,1,2);out=sys.argv[5]
c=cv2.VideoCapture(fn);fps=c.get(5);n0=int(round(t0*fps));step=1 if t1>t0 else -1
fr=range(n0,int(t1*fps),step)
if step<0:
    c.set(1,int(t1*fps));B=[]
    for i in range(n0-int(t1*fps)+1):B.append(cv2.cvtColor(c.read()[1],6))
    it=((n0-j,B[len(B)-1-j]) for j in range(len(B)))
else:
    c.set(1,n0)
    def g():
        for i in fr:
            ok,x=c.read()
            if not ok:return
            yield i,cv2.cvtColor(x,6)
    it=g()
i,p=next(it);R=[(i/fps,*P.ravel(),0)];T={};pts=P;V=[]
def show(i,g,pts):
    v=cv2.cvtColor(g,8)
    for q in pts.reshape(-1,2):cv2.circle(v,(int(q[0]),int(q[1])),9,(0,0,255),3)
    cv2.putText(v,f'{i/fps:.1f}',(20,80),0,3,(0,255,255),6);return cv2.resize(v,(480,270),interpolation=3)
V.append(show(i,p,pts));k=0
for i,g in it:
    q,s,_=cv2.calcOpticalFlowPyrLK(p,g,pts,None,winSize=(45,45),maxLevel=4)
    b,s2,_=cv2.calcOpticalFlowPyrLK(g,p,q,None,winSize=(45,45),maxLevel=4)
    e=float(np.abs(b-pts).max());pts=q;p=g;k+=1;R.append((i/fps,*pts.ravel(),e))
    if k%max(1,len(fr)//16)==0:V.append(show(i,g,pts))
csv.writer(open(out+'.csv','w')).writerows(R)
while len(V)%4:V.append(V[0]*0)
cv2.imwrite(out+'.jpg',np.vstack([np.hstack(V[i:i+4]) for i in range(0,len(V),4)]))
