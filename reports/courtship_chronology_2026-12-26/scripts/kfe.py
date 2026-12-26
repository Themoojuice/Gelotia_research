import sys;from reg import *;import pickle
cv2.setNumThreads(1)
c,step=sys.argv[1],float(sys.argv[2])
S=cv2.SIFT_create(2500);o={}
for t,f in frames(c,1/step,0,999,2560):
    s=cv2.resize(f,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA);g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY)
    k,d=S.detectAndCompute(g,None)
    if d is None or cv2.Laplacian(g,cv2.CV_64F).var()<float(sys.argv[3] if len(sys.argv)>3 else 150):continue
    o[(c,round(t,1))]=(np.float32([x.pt for x in k])/.4,d);cv2.imwrite(f'kf/{c}_{t:05.1f}.jpg',f)
pickle.dump(o,open(f'kf/{c}.pkl','wb'));print(c,len(o))
