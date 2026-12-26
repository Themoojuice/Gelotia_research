import pickle,numpy as np,cv2
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr
exec(open('sol.py').read().split("pickle.dump((P")[0])
nodes=sorted(done);ix={k:i for i,k in enumerate(nodes)}
g=np.float32([[x,y] for x in np.linspace(100,2460,8) for y in np.linspace(80,1360,6)])
S={ref:np.eye(3)}
def sim(a,b,M):
    q=cv2.perspectiveTransform(g[None],M)[0];ok=(q[:,0]>0)&(q[:,0]<2560)&(q[:,1]>0)&(q[:,1]<1440)
    if ok.sum()<4:return None
    A,_=cv2.estimateAffinePartial2D(g[ok],q[ok],method=cv2.LMEDS)
    return None if A is None else (np.vstack([A,[0,0,1]]),g[ok],q[ok])
order=sorted(done,key=lambda k:D[k])
for k in order[1:]:
    a,c=par[k];M=E[(k,a)][1];r=sim(k,a,M);S[k]=S[a]@(r[0] if r else np.eye(3))
S0=dict(S)

def solve(rows,n,wref):
    I=[];J=[];V=[];B=[]
    for r,(ii,jj,rhs,w) in enumerate(rows):
        I+=[r,r];J+=[ii,jj];V+=[w,-w];B.append(rhs*w)
    r=len(rows);I.append(r);J.append(ix[ref]);V.append(1e3);B.append(wref*1e3)
    return lsqr(coo_matrix((V,(I,J)),shape=(r+1,n)).tocsr(),np.array(B),iter_lim=20000,atol=1e-12,btol=1e-12)[0]
ed=[]
for (a,b),(c,M) in E.items():
    if a>b or a not in ix or b not in ix:continue
    r=sim(a,b,M)
    if r is None:continue
    T,p,q=r;ed.append((a,b,min(c,400)**.5*(len(p)/48+.05),T,p.mean(0),(T@[*p.mean(0),1])[:2]))
n=len(nodes)
# T maps a->b ; S_a = S_b T  => log s_a - log s_b = log sT ; th same (unwrap with tree)
def lt(T):return np.log(np.hypot(*T[:2,0])),np.arctan2(T[1,0],T[0,0])
t0={k:lt(S0[k])[1] for k in nodes}
wt=np.ones(len(ed))
for it in range(5):
    ls=solve([(ix[a],ix[b],lt(T)[0],w*z) for (a,b,w,T,p,q),z in zip(ed,wt)],n,0)
    R=[]
    for (a,b,w,T,p,q),z in zip(ed,wt):
        d=lt(T)[1];d0=t0[a]-t0[b];d+=2*np.pi*np.round((d0-d)/(2*np.pi));R.append((ix[a],ix[b],d,w*z))
    th=solve(R,n,0)
    e=np.array([np.hypot(ls[ix[a]]-ls[ix[b]]-lt(T)[0],th[ix[a]]-th[ix[b]]-r[2]) for (a,b,w,T,p,q),r in zip(ed,R)])
    wt=1/(1+(e/.05)**2)
print('median edge err (scale/rot)',np.median(e))
Rm={k:np.exp(ls[ix[k]])*np.array([[np.cos(th[ix[k]]),-np.sin(th[ix[k]])],[np.sin(th[ix[k]]),np.cos(th[ix[k]])]]) for k in nodes}
ws=wt.copy()
for it in range(6):
    xy=[]
    for d in (0,1):
        xy.append(solve([(ix[a],ix[b],(Rm[b]@q-Rm[a]@p)[d],w*z/np.exp(ls[ix[a]])) for (a,b,w,T,p,q),z in zip(ed,ws)],n,0))
    e=np.array([np.hypot(*[xy[d][ix[a]]-xy[d][ix[b]]-(Rm[b]@q-Rm[a]@p)[d] for d in (0,1)])/np.exp(ls[ix[a]]) for a,b,w,T,p,q in ed])
    ws=wt/(1+(e/60)**2)
print('median edge offset px',np.median(e))
for k in nodes:
    S[k]=np.eye(3);S[k][:2,:2]=Rm[k];S[k][:2,2]=[xy[0][ix[k]],xy[1][ix[k]]]
pickle.dump((S,S0),open('sims.pkl','wb'))
A=dict(m=[],f=[])
O=[('f','154739',5,None,(1884,1000)),('m','154739',5,None,(577,308)),
('m','155924',0,(1024,552),(1031,620)),('m','155924',12,(0,0),(0,0)),
('m','160003',0,(1199,452),(1194,636)),('m','160003',30,(1283,899),(1188,700)),('m','160003',36,(1401,227),(1270,432)),('m','160003',66,(1125,501),(1051,680)),
('m','161532',29,(1462,783),(1389,830)),('m','161532',47,(1278,816),(1242,627)),('m','161532',51,(1293,661),(1251,483)),
('m','162117',2,(1052,783),(1088,612)),('m','162117',28,(1182,927),(1166,792)),('m','162117',54,(1449,669),(1440,494)),('m','162117',62,(1312,671),(1290,522)),
('f','162117',39,(893,832),(860,598)),('f','162117',43.5,(1003,732),(913,498)),
('m','162441',10,(887,797),(882,711)),('f','162624',12,None,(1120,736)),('f','162624',81,(937,740),(1050,535)),
('m','162624',0,(775,795),(725,625)),('m','162624',27,(1250,780),(1270,570)),('m','162624',45,(1135,755),(1160,500)),('m','162624',60,(1075,810),(1110,600)),('m','162624',132,(885,820),(920,600)),
('m','162852',14,(1530,1020),(1365,780))]
for s,c,t,tail,hd in O:
    k=min((q for q in nodes if q[0]==c),key=lambda q:abs(q[1]-t))
    f=lambda p:(S[k]@[*p,1])[:2]
    if hd==(0,0):continue
    h=f(hd);l=ang=None
    if tail:v=h-f(tail);l=np.hypot(*v).round(1);ang=np.degrees(np.arctan2(v[0],-v[1])).round()
    print(s,c,t,k[1],h.round().astype(int),'BL',l,'heading',ang,'scale',round(np.hypot(*S[k][:2,0]),3),'| tree',(S0[k]@[*hd,1])[:2].round().astype(int))
print('--- consistency')
S1={k:S[k].copy() for k in nodes}
# displacement male(162117@~30)->female(162117@39) by each route: tree restricted to edges set
def route(filt,a0,b0):
    import heapq
    Q={a0:(0,np.eye(3),None)};h=[(0,a0)];dn=set()
    while h:
        d,a=heapq.heappop(h)
        if a in dn:continue
        dn.add(a)
        if a==b0:break
        for b,c,M in G[a]:
            if not filt(a,b):continue
            r=sim(b,a,E[(b,a)][1])
            if r is None:continue
            nd=d+1/c
            if nd<Q.get(b,(9e9,))[0]:Q[b]=(nd,Q[a][1]@r[0],a);heapq.heappush(h,(nd,b))
    if b0 not in Q:return None
    p=[b0]
    while Q[p[-1]][2]:p.append(Q[p[-1]][2])
    return Q[b0][1],p[::-1]
def nr(c,t):return min((q for q in nodes if q[0]==c),key=lambda q:abs(q[1]-t))
for nm,filt in (('only162117',lambda a,b:a[0]==b[0]=='162117'),('via161532',lambda a,b:not(a[0]==b[0]=='162117' and (a[1]<45)!=(b[1]<45) ) and not (a[0]==b[0]=='162117' and (a[1]<33.5)!=(b[1]<33.5)))):
    r=route(filt,nr('162117',28),nr('162117',39))
    if r is None:print(nm,'none');continue
    T,p=r;x=(T@[860,598,1])[:2];print(nm,'female head in male-frame px',x.round(),'BL in px',135,'dist BL',np.hypot(*(x-[1166,792]))/135,[(a[0][2:],a[1]) for a in p],[E[(p[i],p[i+1])][0] for i in range(len(p)-1)])
