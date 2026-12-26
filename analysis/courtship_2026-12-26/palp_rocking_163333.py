"""Rocking of the raised palps in video 20261226_163333. Needs a 1280-pixel copy named p163333.mp4 in the working folder.
Run: python palp_rocking_163333.py "[(19,32,435,415),(44,70,560,590),(83,91,450,410)]"  (start s, end s, x and y of the head)"""
import cv2,numpy as np
c=cv2.VideoCapture('p163333.mp4'); fps=c.get(5)
def run(a,b,hx,hy):  # head template centred hx,hy at time a (1280 px copy)
    c.set(cv2.CAP_PROP_POS_MSEC,a*1000); ok,f=c.read(); g=cv2.cvtColor(f,6)
    x,y=hx,hy; T=g[y-45:y+45,x-55:x+55].copy(); out=[]
    for i in range(int((b-a)*fps)-1):
        ok,f=c.read()
        if not ok: break
        g=cv2.cvtColor(f,6); y0=max(0,y-90);x0=max(0,x-110)
        r=cv2.matchTemplate(g[y0:y+90,x0:x+110],T,5); _,q,_,p=cv2.minMaxLoc(r); x=x0+p[0]+55; y=y0+p[1]+45
        if q<.6: out.append((np.nan,np.nan)); continue
        roi=g[max(0,y-190):y-55,x-75:x+75]; d=(cv2.GaussianBlur(roi,(5,5),0)<75)
        def top(m):
            r=np.where(m.sum(1)>=8)[0]; return (roi.shape[0]-r[0]) if len(r) else np.nan
        out.append((top(d[:,:75]),top(d[:,75:])))
    return np.array(out,float)
import sys
for a,b,hx,hy in eval(sys.argv[1]):
    o=run(a,b,hx,hy); s=o[:,1]-o[:,0]; ok=np.isfinite(s); print(a,b,'tracked',ok.mean().round(2),'heights',np.nanmedian(o,0),'sd L,R',np.nanstd(o,0).round(1))
    s=np.interp(np.arange(len(s)),np.where(ok)[0],s[ok]); w=int(3*fps); s=s-np.convolve(np.pad(s,w//2,'edge'),np.ones(w)/w,'same')[w//2:w//2+len(s)]
    ac=np.correlate(s,s,'full')[len(s)-1:]; ac/=ac[0]; k=np.arange(int(.4*fps),int(3*fps)); pk=[i for i in k if ac[i]>ac[i-1] and ac[i]>=ac[i+1]]
    print('  autocorr peaks (s, r):',[(round(i/fps,2),round(ac[i],2)) for i in pk][:5])
