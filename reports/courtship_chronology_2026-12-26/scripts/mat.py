import pickle,glob,numpy as np,cv2,sys
from multiprocessing import Pool
A={}
for f in [x for x in sorted(glob.glob('kf/1*.pkl')) if any(q in x for q in sys.argv[2].split(','))]:A.update(pickle.load(open(f,'rb')))
K=sorted(A)
R={k:(p,(lambda x:x/np.sqrt(x.sum(1,keepdims=True)+1e-6)*1)(d)) for k,(p,d) in A.items()}
R={k:(p,np.sqrt(d/ (d.sum(1,keepdims=True)+1e-6)).astype(np.float32)) for k,(p,d) in A.items()}
def one(ij):
    i,j=ij;pa,da=R[K[i]];pb,db=R[K[j]]
    s=da@db.T;ix=np.argpartition(-s,2,1)[:,:2]
    v=np.take_along_axis(s,ix,1);o=np.argsort(-v,1);ix=np.take_along_axis(ix,o,1);v=np.take_along_axis(v,o,1)
    d1=np.sqrt(np.maximum(0,2-2*v[:,0]));d2=np.sqrt(np.maximum(0,2-2*v[:,1]))
    m=d1<.78*d2
    if m.sum()<12:return None
    M,ms=cv2.findHomography(pa[m],pb[ix[m,0]],cv2.RANSAC,8)
    n=0 if M is None else int(ms.sum())
    return (i,j,n,M) if n>=14 else None
if __name__=='__main__':
    cv2.setNumThreads(1)
    lk=sys.argv[3] if len(sys.argv)>3 else ""
    P=[(i,j) for i in range(len(K)) for j in range(i+1,len(K)) if lk in (K[i][0],K[j][0]) or not lk]
    with Pool(4) as p:r=[x for x in p.imap_unordered(one,P,64) if x]
    pickle.dump((K,r),open('kf/match_'+sys.argv[1]+'.pkl','wb'))
    import collections
    print(len(K),len(r));par=list(range(len(K)))
    def f(a):
        while par[a]!=a:a=par[a]
        return a
    for i,j,n,M in r:par[f(i)]=f(j)
    g=collections.defaultdict(list)
    for i in range(len(K)):g[f(i)].append(K[i])
    for v in g.values():print(len(v),[f'{a[0][2:]}@{a[1]:.0f}' for a in v])
