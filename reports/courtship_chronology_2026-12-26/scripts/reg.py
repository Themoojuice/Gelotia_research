import sys,subprocess,numpy as np,cv2
D='/mnt/user-data/uploads/Gelotia_vids/Gelotia_vids/boxingDay_Amazement_AI/20261226_%s_ai.mp4'
def frames(c,fps,ss=0,d=999,w=2560):
    h=round(w*1440/2560)
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',D%c,'-vf',f'fps={fps},scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    k=0
    while True:
        b=p.stdout.read(w*h*3)
        if len(b)<w*h*3:break
        yield ss+k/fps,np.frombuffer(b,np.uint8).reshape(h,w,3);k+=1
sift=cv2.SIFT_create(5000)
def feat(g):
    g=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY);s=cv2.resize(g,None,fx=.5,fy=.5)
    k,d=sift.detectAndCompute(s,None)
    return np.float32([x.pt for x in k])*2 if k else np.zeros((0,2),np.float32),d
bf=cv2.BFMatcher()
def H(a,b):
    if a[1] is None or b[1] is None or len(a[0])<20 or len(b[0])<20:return None,0
    m=[x for x,y in bf.knnMatch(a[1],b[1],k=2) if x.distance<.72*y.distance]
    if len(m)<15:return None,0
    M,mask=cv2.findHomography(a[0][[x.queryIdx for x in m]],b[0][[x.trainIdx for x in m]],cv2.RANSAC,5)
    return (M,int(mask.sum())) if M is not None and mask.sum()>14 else (None,0)
