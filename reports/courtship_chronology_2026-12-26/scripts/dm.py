import sys,pickle;from reg import *
cv2.setNumThreads(1);cv2.setRNGSeed(1)
c=sys.argv[1];FPS=5
import subprocess
def fr(c):
    pr=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',D%c],capture_output=True,text=True).stdout.strip().split(',')
    W,H0=int(pr[0]),int(pr[1]);w,h=W//2,H0//2
    p=subprocess.Popen(['ffmpeg','-v','error','-i',D%c,'-vf',f'fps={FPS},scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    k=0
    while True:
        b=p.stdout.read(w*h*3)
        if len(b)<w*h*3:break
        yield k/FPS,np.frombuffer(b,np.uint8).reshape(h,w,3);k+=1
S2=cv2.SIFT_create(1500)
P=None;T={};hits=[];n=bad=blur=0
for t,f in fr(c):
    n+=1;g0=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);s=cv2.resize(g0,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    k,d=S2.detectAndCompute(s,None);F=(np.float32([x.pt for x in k])*2 if k else np.zeros((0,2),np.float32),d);g=cv2.GaussianBlur(g0,(5,5),0)
    sh=cv2.Laplacian(s,cv2.CV_64F).var()
    if P is not None:
        M,i=H(P[1],F)
        if M is None:bad+=1
        else:
            T[t]=M;hh,ww=g.shape
            w=cv2.warpPerspective(P[2],M,(ww,hh));m=cv2.warpPerspective(np.full_like(g,255),M,(ww,hh));m=cv2.erode(m,np.ones((15,15),np.uint8))
            df=cv2.absdiff(w,g)
            for dx,dy in((2,0),(-2,0),(0,2),(0,-2)):df=np.minimum(df,cv2.absdiff(np.roll(w,(dy,dx),(0,1)),g))
            df[m<255]=0;q=cv2.boxFilter(df.astype(np.float32),-1,(25,25));med=np.median(q[m==255])+.7 if (m==255).any() else 9
            q[:20]=0;q[-20:]=0;q[:,:20]=0;q[:,-20:]=0
            _,v,_,p=cv2.minMaxLoc(q);hits.append((t,p[0]*2,p[1]*2,round(float(v/med),1),round(sh)))
    P=(t,F,g)
pickle.dump((T,hits),open(f'dm_{c}.pkl','wb'));print(c,'frames',n,'unregistered',bad)
