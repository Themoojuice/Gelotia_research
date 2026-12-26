import pickle,numpy as np,cv2,heapq
E={}
for n in ('early','b','d'):
    K,r=pickle.load(open(f'kf/match_{n}.pkl','rb'))
    for i,j,c,M in r:
        a,b=K[i],K[j]
        if c<18:continue
        if c>E.get((a,b),(0,))[0]:E[(a,b)]=(c,M);E[(b,a)]=(c,np.linalg.inv(M))
G={}
for (a,b),(c,M) in E.items():G.setdefault(a,[]).append((b,c,M))
ref=('161532',2.0)
# shortest path cost = 1/sqrt-ish
D={ref:0};P={ref:np.eye(3)};h=[(0,ref)];done=set();par={}
while h:
    d,a=heapq.heappop(h)
    if a in done:continue
    done.add(a)
    for b,c,M in G[a]:
        nd=d+1/c+.0015
        if nd<D.get(b,9e9):
            D[b]=nd;Q=P[a]@np.linalg.inv(M);P[b]=Q/Q[2,2];par[b]=(a,c);heapq.heappush(h,(nd,b))
pickle.dump((P,D,par),open('poses.pkl','wb'))
print(len(P))
for k in sorted(P):
    q=cv2.perspectiveTransform(np.float32([[[0,0],[2560,0],[2560,1440],[0,1440]]]),P[k])[0]
    if k[1]%8==0:print(k,round(D[k],3),par.get(k),q.round().astype(int).tolist())
