exec(open('sol.py').read().split("pickle.dump((P")[0])
def pose_from(root):
    D={root:0};Q={root:np.eye(3)};h=[(0,root)];dn=set()
    while h:
        d,a=heapq.heappop(h)
        if a in dn:continue
        dn.add(a)
        for b,c,M in G[a]:
            nd=d+1/c+.0015
            if nd<D.get(b,9e9):D[b]=nd;X=Q[a]@np.linalg.inv(M);Q[b]=X/X[2,2];heapq.heappush(h,(nd,b))
    return Q,D
Q,D=pose_from(('154739',5.0))
W=lambda k,p:cv2.perspectiveTransform(np.float32([[p]]),Q[k])[0,0]
def ang(v):return np.degrees(np.arctan2(v[1],v[0]))
def d(a,b):return abs((a-b+180)%360-180)
L=[(('154739',5.0),(1723,1102),(1906,1149),(487,383),(350,326)),
(('154212',54.0),(1933,988),(2032,1118),(336,328),(165,355)),
(('154212',30.0),(2022,948),(2117,1137),None,None),
(('153914',102.0),(1558,595),(1648,707),(426,566),None),
(('153914',60.0),(2190,426),(2239,482),(840,814),(757,832))]
for k,fh,ft,mh,mt in L:
    F,T=W(k,fh),W(k,ft);line=[k,'F',F.round(),'BL',np.hypot(*(F-T)).round()]
    mm=W(k,mh) if mh else W(('154212',54.0),(336,328))
    b=ang(mm-F);line+=['M',mm.round(),'dist',round(np.hypot(*(mm-F))/190,1),'F-BL','her axis off him',round(d(ang(F-T),b))]
    if mt:line+=['his axis off her',round(d(ang(mm-W(k,mt)),ang(F-mm)))]
    print(*line)
for k,h,t in [(('155924',0.0),(1031,620),(1024,552)),(('160003',0.0),(1194,636),(1199,452)),(('160003',30.0),(1188,700),(1283,899)),(('160003',36.0),(1270,432),(1401,227)),(('160003',66.0),(1051,680),(1125,501))]:
    a,b=W(k,h),W(k,t);print('male',k,a.round(),'BLpx',np.hypot(*(a-b)).round(),'cost',round(D[k],3))
print('corner knob/moss153914@36',W(('153914',36.0),(1280,720)),D[('153914',36.0)])
