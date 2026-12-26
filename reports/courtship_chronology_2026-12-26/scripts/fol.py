import sys,pickle,subprocess,numpy as np,cv2
# fol.py clip half cell cols out t:x:y ... [-r t0 t1]  crops at 5fps following bark transforms from seeds
a=sys.argv[1:];r=(0,1e9)
if '-r' in a:i=a.index('-r');r=(float(a[i+1]),float(a[i+2]));a=a[:i]
c,hw,cell,cols,out=a[0],int(a[1]),int(a[2]),int(a[3]),a[4]
V='/mnt/user-data/uploads/Gelotia_vids/Gelotia_vids/boxingDay_Amazement_AI/20261226_%s_ai.mp4'%c
T,_=pickle.load(open('dm_%s.pkl'%c,'rb'));T={round(k*5):v for k,v in T.items()}
S=[tuple(map(float,s.split(':'))) for s in a[5:]]
def tr(M,p):
    q=M@np.array([p[0]/2,p[1]/2,1]);return q[0]/q[2]*2,q[1]/q[2]*2
pos={}
for t,x,y in S:
    k=round(t*5);p=(x,y);pos[k]=(0,p)
    j=k;p=(x,y)
    while j+1 in T:
        p=tr(T[j+1],p);j+=1
        if j not in pos or pos[j][0]>j-k:pos[j]=(j-k,p)
    j=k;p=(x,y)
    while j in T and j>0:
        p=tr(np.linalg.inv(T[j]),p);j-=1
        if j not in pos or pos[j][0]>k-j:pos[j]=(k-j,p)
pr=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',V],capture_output=True,text=True).stdout.strip().split(',')
W,H=int(pr[0]),int(pr[1])
p=subprocess.Popen(['ffmpeg','-v','error','-i',V,'-vf','fps=5','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
tiles=[];k=0;miss=[]
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    if r[0]<=k/5<r[1]:
        if k in pos:
            f=np.frombuffer(b,np.uint8).reshape(H,W,3);x,y=pos[k][1]
            if -hw<x<W+hw and -hw<y<H+hw:
                g=cv2.warpAffine(f,np.float32([[1,0,hw-x],[0,1,hw-y]]),(2*hw,2*hw))
                g=cv2.resize(g,(cell,cell),interpolation=cv2.INTER_AREA);cv2.putText(g,'%.1f'%(k/5),(2,13),0,.45,(0,255,255),1);tiles.append(g)
            else:miss.append(k/5)
        else:miss.append(k/5)
    k+=1
while len(tiles)%cols:tiles.append(np.zeros((cell,cell,3),np.uint8))
if tiles:cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]),[1,88])
def runs(m):
    o=[]
    for t in m:
        if o and t-o[-1][1]<.21:o[-1][1]=t
        else:o.append([t,t])
    return o
print(c,out,'frames',len(tiles),'no position:',runs(miss))
