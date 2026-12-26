from reg import *
import sys
S=cv2.SIFT_create(3000,contrastThreshold=0.01)
def run(c,a,b,pa,pb,back=False):
    P=None;T=np.eye(3);bad=0;n=0
    for t,f in frames(c,15,a,b-a,1280):
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);k,d=S.detectAndCompute(g,None);p=np.float32([x.pt for x in k])
        if P is not None:
            n+=1;g0,p0,d0=P;A=None
            m=[x for x,y in bf.knnMatch(d,d0,k=2) if x.distance<.8*y.distance]
            if len(m)>=8:
                A,ms=cv2.estimateAffinePartial2D(p[[x.queryIdx for x in m]],p0[[x.trainIdx for x in m]],method=cv2.RANSAC,ransacReprojThreshold=4)
                if A is not None and (ms.sum()<8 or not .8<np.hypot(*A[:,0])<1.25):A=None
            if A is None:
                bad+=1;w=cv2.createHanningWindow((1280,720),cv2.CV_32F);(dx,dy),r=cv2.phaseCorrelate(np.float32(g),np.float32(g0),w);A=np.array([[1,0,dx],[0,1,dy]],float);print('  phase',round(t,2),round(dx),round(dy),round(r,3))
            T=T@np.vstack([A,[0,0,1]])
        P=(g,p,d)
    x=(T@[pb[0]/2,pb[1]/2,1])[:2]*2
    print(c,a,b,'frames',n,'fallback',bad,'end head in start px',x.round(),'scale',np.hypot(*T[:2,0]).round(2),'disp',np.hypot(*(x-np.array(pa))).round(),flush=True)
r=[('162117',28,39.07,(1166,792),(860,598)),('162117',43.5,54.07,(913,498),(1440,494))]
i=int(sys.argv[1]);run(*r[i])
