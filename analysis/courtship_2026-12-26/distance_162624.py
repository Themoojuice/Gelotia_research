import cv2,numpy as np,subprocess,sys
O=sys.argv[1]
def frames(c,ss,d,fps):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'{O}/20261226_{c}.mp4','-vf',f'fps={fps},scale=2560:1440','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    k=0
    while 1:
        b=p.stdout.read(2560*1440*3)
        if len(b)<2560*1440*3: break
        yield ss+k/fps,np.frombuffer(b,np.uint8).reshape(1440,2560,3); k+=1
sf=cv2.SIFT_create(5000);bf=cv2.BFMatcher()
def ft(f):
    k,d=sf.detectAndCompute(cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5),None);return np.float32([x.pt for x in k])*2 if k else np.zeros((0,2),np.float32),d
T=None;prev=None;chain=[]
keep={}
for t,f in frames('162624',6.4,6.4,30):
    cur=ft(f)
    if prev is None: T=np.eye(3);chain.append((t,T,cur));keep[t]=f
    else:
        best=(0,None,None)
        for tt,TT,c in chain[-10:]:
            if cur[1] is None or c[1] is None or len(cur[0])<20: continue
            m=[a for a,b in bf.knnMatch(cur[1],c[1],k=2) if a.distance<.72*b.distance]
            if len(m)<15: continue
            M,i=cv2.estimateAffinePartial2D(cur[0][[x.queryIdx for x in m]],c[0][[x.trainIdx for x in m]],ransacReprojThreshold=6)
            if M is not None and i.sum()>best[0]: best=(int(i.sum()),TT@np.vstack([M,[0,0,1]]),tt)
        if best[0]>=14: chain.append((t,best[1],cur));keep[t]=f
        print(round(t,1),best[0],best[2], None if best[1] is None else (np.round(best[1][:2,2]),round(np.hypot(*best[1][:2,0]),3)))
    prev=1
import pickle; pickle.dump([(t,T) for t,T,_ in chain],open('m24b.pkl','wb'))
for t in (6.4,9,9.5,10,10.5,11,12):
    k=min(keep,key=lambda q:abs(q-t)); cv2.imwrite(f'k{k:.1f}.jpg',keep[k]); 
