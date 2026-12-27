import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md, csv, collections
from matplotlib import font_manager as fm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, FancyBboxPatch, FancyArrowPatch
from datetime import datetime as D, timedelta as T
have={f.name for f in fm.fontManager.ttflist}
plt.rcParams['font.family']=[x for x in ('Lato','Carlito','Segoe UI','Arial') if x in have][0]
plt.rcParams.update({'font.size':11,'hatch.linewidth':1.1,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#8a8a84'})
G,O,B,R,K,M='#1f8a6b','#c8612b','#2f69b3','#8c2a1a','#222222','#6b655a'
OUT='C:/Users/Brend/Desktop/Watts_Ingest/Gelotia_vids/Gelotia_research/drafts/v6.0/fig/'
ROOT='C:/Users/Brend/Desktop/Watts_Ingest/Gelotia_vids/Gelotia_research/'
def d(m,dd,h=12,y=2026): return D(y,m,dd,h)
def bar(ax,y,a,b,c,al=.92,h=.34,**k): ax.barh(y,(b-a).total_seconds()/86400,left=md.date2num(a),height=h,color=c,alpha=al,lw=0,zorder=2,**k)
def win(ax,y,a,b,c,h=.34): ax.barh(y,(b-a).total_seconds()/86400,left=md.date2num(a),height=h,facecolor='white',edgecolor=c,hatch='////',lw=1.2,zorder=2)
def dots(ax,y,ds,c,open_=False): ax.scatter(ds,[y]*len(ds),s=42,facecolor='white' if open_ else K,edgecolor=K if open_ else 'white',lw=1.5 if open_ else 1,zorder=5)
def cross(ax,y,x): ax.scatter([x],[y],marker='X',s=95,color=R,edgecolor='white',lw=1,zorder=6)
def dotted(ax,y,a,b,c): ax.plot([a,b],[y,y],ls=(0,(1.5,2)),color=c,lw=2,zorder=2)
def frame(ax,labels,a,b,step=7,start=None):
    ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels); ax.invert_yaxis(); ax.tick_params(axis='y',length=0)
    ax.set_xlim(a,b); t=[];x=start or a
    while x<=b: t.append(x); x+=T(days=step)
    ax.set_xticks(t); ax.set_xticklabels([f'{x.day} {x:%b}' for x in t],color='#444')
    ax.grid(axis='x',color='#e6e1d6',lw=.9,zorder=0); ax.set_axisbelow(True)
def save(f,n): f.savefig(OUT+n,dpi=200,facecolor='white',pil_kwargs={'quality':92} if n.endswith('jpg') else {}); plt.close(f)

# Fig 13
f,ax=plt.subplots(figsize=(9.8,4.9)); f.subplots_adjust(left=.235,right=.985,top=.9,bottom=.17)
frame(ax,['Female A, clutch 1','Female A, clutch 2','Second female, 55 m away (S1b)','Female B, clutch 1 (indoors)','Adult males on female A’s tree'],d(11,10,0,2024),d(1,31,0,2025),7,d(11,11,0,2024)); ax.set_ylim(4.55,-.75)
em=d(12,25,14,2024)
ax.axvline(em,color=K,ls=(0,(4,3)),lw=1.4,zorder=1); f.text(.62,.945,'Both broods out on 25 December 2024',ha='center',weight='bold',color=K)
win(ax,0,d(11,15,0,2024),d(11,18,0,2024),G); bar(ax,0,d(11,18,0,2024),em,G); ax.text(d(12,6,0,2024),0,'34–40 days, from recollection',color='white',ha='center',va='center',weight='bold')
ax.text(d(11,15,0,2024),-.32,'laid 15–17 Nov (estimated from recollection)',color=K,fontsize=10)
ax.text(d(12,26,12,2024),0,'mother on nest; brood still there 27 Dec',color=K,va='center',fontsize=10)
dots(ax,1,[d(1,1,14,2025)],G); win(ax,1,d(1,1,18,2025),d(1,6,10,2025),G); bar(ax,1,d(1,6,10,2025),d(1,17,0,2025),G); dotted(ax,1,d(1,17,0,2025),d(1,23,0,2025),G)
ax.text(d(12,26,12,2024),1.02,'gravid',va='center',fontsize=10); ax.text(d(12,26,12,2024),.68,'eggs seen 6 and 8 Jan; she had left by 17 Jan',fontsize=10)
dots(ax,2,[d(1,8,12,2025),d(1,9,12,2025)],G); win(ax,2,d(1,9,20,2025),d(1,25,11,2025),G); bar(ax,2,d(1,25,11,2025),d(1,27,0,2025),G); ax.text(d(1,7,0,2025),2,'gravid 8–9 Jan',ha='right',va='center',fontsize=10); ax.text(d(1,27,0,2025),1.7,'on a nest 25–26 Jan',ha='right',fontsize=10)
ax.scatter([d(11,14,12,2024)],[3],marker='D',s=45,color=O,zorder=5); ax.text(d(11,11,0,2024),2.68,'collected gravid 14 Nov',fontsize=10)
bar(ax,3,d(11,19,0,2024),d(12,8,0,2024),O); bar(ax,3,d(12,8,0,2024),em,O,.38); ax.text(d(11,28,12,2024),3,'on the sac, 19 days',color='white',ha='center',va='center',weight='bold'); ax.text(d(12,16,18,2024),3,'off the sac, 17 days',ha='center',va='center')
ax.text(d(12,7,0,2024),3.36,'laid 19 Nov, out 25 Dec: 36 days',ha='center',fontsize=10); ax.text(d(12,27,0,2024),3,'released with brood 27 Dec',va='center',fontsize=10)
ms=[d(12,19,16,2024),d(12,27,9,2024),d(12,29,11,2024),d(1,1,14,2025),d(1,6,12,2025)]
ax.scatter(ms,[4]*5,marker='D',s=48,color=M,zorder=5)
for x,t in zip(ms,['19 Dec','27','29','1 Jan','6']): ax.text(x,3.75,t,ha='center',fontsize=10,color=K)
f.legend(handles=[Patch(color=G,label='wild'),Patch(color=O,label='indoors'),Patch(fc='white',ec=M,hatch='////',label='laying window'),Line2D([],[],marker='o',ls='',color=K,label='gravid female'),Line2D([],[],ls=(0,(1.5,2)),color=G,lw=2,label='fate unknown')],loc='lower center',ncol=5,frameon=False,fontsize=10,bbox_to_anchor=(.58,0))
save(f,'f11_chart2425.jpg')

# Fig 20
f,ax=plt.subplots(figsize=(9.8,3.7)); f.subplots_adjust(left=.16,right=.985,top=.96,bottom=.24)
frame(ax,['Female A’s attempts','Her nest site'],d(11,28,0,2025),d(1,19),7,d(12,1,0,2025)); ax.set_ylim(1.6,-.75); y5=2025
dots(ax,0,[d(12,1,18,y5),d(12,8,21,y5)],G); bar(ax,0,d(12,2,6,y5),d(12,4,0,y5),G); win(ax,0,d(12,4,0,y5),d(12,6,15,y5),R); cross(ax,0,d(12,6,15,y5))
ax.text(d(12,6,18,y5),-.34,'1 (A3): laid 1–2 Dec',fontsize=10,ha='right'); ax.text(d(12,8,0,y5),-.34,'gravid again, 8 Dec',fontsize=10); ax.text(d(12,1,0,y5),.45,'sac taken 3–6 Dec;\nfemale survived',fontsize=10)
dotted(ax,0,d(12,10,0,y5),d(12,19,12,y5),M); ax.text(d(12,14,18,y5),.36,'2 (A4): laid and lost\nby my count; missing',fontsize=10,ha='center',va='center')
dots(ax,0,[d(12,20,11,y5)],G); ax.text(d(12,20,0,y5),-.34,'back 20 Dec, with prey',fontsize=10)
win(ax,0,d(12,20,18,y5),d(12,25,17,y5),G); bar(ax,0,d(12,25,17,y5),d(12,29,18,y5),G); dots(ax,0,[d(12,25,17,y5),d(12,28,11,y5),d(12,29,12,y5)],G)
ax.text(d(12,26,0,y5),.45,'3 (A5): on the sheet\n25, 28 and 29 Dec',fontsize=10,ha='center')
dotted(ax,0,d(12,30,12,y5),d(1,8,12),M); ax.text(d(1,3,12),.36,'4 (A6): by my\ncount only',fontsize=10,ha='center',va='center')
dots(ax,0,[d(1,9,18)],G); dots(ax,0,[d(1,13,12)],G,True); ax.text(d(1,9,0),.36,'back 9 Jan',fontsize=10,ha='center',va='center'); ax.text(d(1,12,12),-.34,'gravid, “attempt #5”',fontsize=10,ha='center')
ax.scatter([d(12,6,15,y5)],[1.1],marker='v',s=70,color=M,zorder=5); ax.scatter([d(12,9,18,y5)],[1.1],marker='D',s=50,color=B,zorder=5)
ax.text(d(12,6,0,y5),1.1,'silk remnant, 6 Dec',ha='right',va='center',fontsize=10) if False else ax.text(d(12,1,0,y5),1.42,'silk remnant, 6 Dec',fontsize=10); ax.text(d(12,10,12,y5),1.1,'an older juvenile at the old spot, 9 Dec',va='center',fontsize=10)
f.legend(handles=[Line2D([],[],marker='o',ls='',color=K,label='photograph or video'),Line2D([],[],marker='o',ls='',mfc='white',mew=1.6,color=K,label='my note only'),Line2D([],[],marker='X',ls='',ms=9,color=R,label='clutch lost'),Patch(fc='white',ec=M,hatch='////',label='date uncertain'),Line2D([],[],ls=(0,(1.5,2)),color=M,lw=2,label='missing from her site')],loc='lower center',ncol=5,frameon=False,fontsize=10,bbox_to_anchor=(.55,0))
save(f,'f20_chartA2526.jpg')

# Fig 23
allc=collections.Counter();mc=collections.Counter()
for r in csv.DictReader(open(ROOT+'data/record_days.csv',encoding='utf-8-sig')):
    m=int(r['month']); allc[m]+=1; mc[m]+=str(r['adult_male']).strip().lower() in('1','true','yes')
print(sum(allc.values()),sum(mc.values()),dict(allc),dict(mc))
f,ax=plt.subplots(figsize=(9.8,3.35)); f.subplots_adjust(left=.07,right=.985,top=.87,bottom=.12)
for m in range(1,13):
    ax.bar(m-.2,allc[m],.36,color='#a39d92',zorder=2); ax.text(m-.2,allc[m]+.5,allc[m],ha='center',fontsize=10,color=K)
    if mc[m]: ax.bar(m+.2,mc[m],.36,color=O,zorder=2)
    ax.text(m+.2,mc[m]+.5,mc[m],ha='center',fontsize=10,color=K)
ax.set_xticks(range(1,13)); ax.set_xticklabels('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()); ax.set_ylabel('Days with a record'); ax.set_ylim(0,34); ax.grid(axis='y',color='#e6e1d6',lw=.9); ax.set_axisbelow(True); ax.tick_params(length=0)
f.legend(handles=[Patch(color='#a39d92',label='any record'),Patch(color=O,label='adult male')],loc='upper center',ncol=2,frameon=False)
save(f,'f21_monthly.jpg')

# Fig 24
i=lambda y,m:(y-2024)*12+m-7
W={'Gravid female':(G,[(2024,11),(2025,1),(2025,12),(2026,1),(2026,11),(2026,12)],[(2024,11),(2026,11)]),
'Female on nest or egg sac':(G,[(2024,11),(2024,12),(2025,1),(2025,12),(2026,4),(2026,5),(2026,10),(2026,11),(2026,12)],[(2024,11),(2024,12),(2026,11),(2026,12)]),
'Hatched young in the nest':(G,[(2024,12),(2026,12)],[(2024,12),(2026,12)]),
'Spiderlings outside the nest':(G,[(2024,12)],[(2024,12),(2026,12)]),
'Older juveniles, young females':(B,[(2025,1),(2025,4),(2025,12),(2026,1),(2026,12)],[]),
'Subadult males':(B,[(2025,1),(2026,1),(2026,8)],[]),
'Moult outside the nest (exuvia)':(B,[(2025,1)],[]),
'Adult males':(O,[(2024,8),(2024,12),(2025,1),(2025,4),(2026,4),(2026,5),(2026,6),(2026,10),(2026,11),(2026,12)],[(2026,10),(2026,11),(2026,12)]),
'Display postures or mating':(O,[(2024,12),(2025,1),(2026,4),(2026,6),(2026,11),(2026,12)],[(2026,10)])}
E=[(2024,m) for m in range(7,13)]+[(2025,m) for m in (1,2,4,7,11,12)]+[(2026,m) for m in (1,4,5,6,7,8,10,11,12)]
f,ax=plt.subplots(figsize=(9.8,4.9)); f.subplots_adjust(left=.235,right=.99,top=.9,bottom=.09)
for a,b in ((i(2024,11),i(2025,4)),(i(2025,11),i(2026,4)),(i(2026,11),i(2026,12))): ax.axvspan(a-.5,b+.5,color='#e3ece8',lw=0,zorder=0)
n=len(W)
for y,(k,(c,w,cp)) in enumerate(W.items()):
    ax.axhline(y,color='#e6e1d6',lw=.8,zorder=1)
    for p in w: ax.scatter(i(*p)-(.17 if p in cp else 0),y,s=62,color=c,edgecolor='white',lw=1,zorder=4)
    for p in cp: ax.scatter(i(*p)+(.2 if p in w else 0),y,s=52,facecolor='white',edgecolor=c,lw=1.9,zorder=5)
for p in E: ax.barh(n+.35,.84,left=i(*p)-.42,height=.42,color='#a39d92',zorder=3)
ax.text(i(2025,7),n-.02,'one adult female, 14 Jul',ha='center',fontsize=9,color=K)
for y,x in ((2024,-.45),(2025,i(2025,1)-.45),(2026,i(2026,1)-.45)): ax.text(x,-.62,str(y),weight='bold',color=K)
for y in (2025,2026): ax.axvline(i(y,1)-.5,color='#c9b9a9',lw=1)
ax.set_yticks(list(range(n))+[n+.35]); ax.set_yticklabels(list(W)+['Months with photographs or video']); ax.set_ylim(n+.8,-1); ax.set_xlim(-.6,29.6)
ax.set_xticks(range(30)); ax.set_xticklabels(['JFMAMJJASOND'[(x+6)%12] for x in range(30)],color='#444'); ax.tick_params(length=0)
f.legend(handles=[Line2D([],[],marker='o',ls='',color=K,ms=8,label='wild'),Line2D([],[],marker='o',ls='',mfc='white',mew=1.8,color=K,ms=7,label='captive'),Patch(color='#e3ece8',label='wet season (approx. Nov–Apr)')],loc='upper right',ncol=3,frameon=False,bbox_to_anchor=(.99,1))
save(f,'f22_seasonal.jpg')

# Fig 25
L=['D1 · tree 1, low','E1 · tree 1, high','G1 · tree 2, lower site','D2 · tree 1, low, same hollow (nest X)','J1 · tree 3 (nest Y)','K1 · tree 3, under a knob','Tree 4, nest 1','Tree 4, nest 2','R1 · Redlynch','M1 · female M (indoors)','C1 · female C (indoors)']
f,ax=plt.subplots(figsize=(9.8,6.1)); f.subplots_adjust(left=.265,right=.985,top=.97,bottom=.17)
frame(ax,L,d(10,24,0),d(12,29,0),7,d(10,26,0)); ax.set_ylim(10.6,-1.3)
end=d(12,27,14)
def at(*x): return [d(m,q,18) for m,q in x]
ax.scatter([d(10,25,16),d(10,31,12),d(11,14,18),d(12,23,18),d(12,26,16)],[-.85]*5,marker='D',s=45,color=O,zorder=5); ax.text(d(11,15,18),-.85,'adult males (tree 1, then tree 3)',va='center',fontsize=10)
win(ax,0,d(10,30,0),d(10,31,12),G); bar(ax,0,d(10,31,12),d(11,2),G); dots(ax,0,at((10,30)),G); cross(ax,0,d(11,2)); ax.text(d(11,3,12),0,'bitten open by 31 Oct',va='center',fontsize=10)
win(ax,1,d(11,18,0),d(11,20,18),G); bar(ax,1,d(11,20,18),d(12,2,16),G); dots(ax,1,at((11,24),(11,25),(11,26)),G); dots(ax,1,[d(11,29,13),d(11,30,18),d(12,1,18)],G,True); cross(ax,1,d(12,2,16)); ax.text(d(12,4),1,'torn open by ants, 2 Dec',va='center',fontsize=10)
bar(ax,2,d(11,24,12),d(11,26,18),G,.4); dots(ax,2,at((11,24),(11,25)),G); dots(ax,2,at((11,26)),G,True); dotted(ax,2,d(11,26,20),d(12,3),G); cross(ax,2,d(12,3,12)); ax.text(d(12,5),2,'eaten, date not known',va='center',fontsize=10)
win(ax,3,d(11,26,18),d(11,29,13),G); bar(ax,3,d(11,29,13),d(12,15,19),G); dots(ax,3,at((11,29),(11,30),(12,1),(12,2),(12,3),(12,5),(12,10),(12,11),(12,14),(12,15)),G); cross(ax,3,d(12,17,18)); bar(ax,3,d(12,23,10),end,G,.4); dots(ax,3,[d(12,23,18),d(12,25,17),d(12,26,15),d(12,27,13)],G); ax.text(end,2.7,'new sheet, 23 Dec ',ha='right',va='center',fontsize=9.5)
win(ax,4,d(11,26,19),d(11,30,18),G); bar(ax,4,d(11,30,18),d(12,23,19),G); dotted(ax,4,d(12,23,19),d(12,25,17),G); cross(ax,4,d(12,25,17)); dots(ax,4,at((11,30),(12,1),(12,2),(12,3),(12,5),(12,8),(12,10),(12,11),(12,14),(12,15),(12,17),(12,20),(12,22)),G); dots(ax,4,[d(12,19,8)],G,True)
def tri(y,x,t,ha='center',dy=-.3): ax.scatter([x],[y-.3],marker='v',s=48,color=B,zorder=6); ax.text(x+T(days=.6) if ha=='left' else x,y-.34 if ha=='left' else y-.47,t,fontsize=9.5,ha=ha,va='center' if ha=='left' else 'bottom',color=K)
tri(4,d(12,12,14),'dark young'); tri(4,d(12,19,15),'skins only')
bar(ax,5,d(12,10,19),d(12,12,8),G,.4); dots(ax,5,at((12,8),(12,10),(12,11)),G); cross(ax,5,d(12,12,14)); ax.text(d(12,7),5,'bark knob fell, 11–12 Dec',va='center',ha='right',fontsize=10)
bar(ax,6,d(12,8,19),d(12,11,19),G,.4); win(ax,6,d(12,11,19),d(12,13,12),G); bar(ax,6,d(12,13,12),end,G); dots(ax,6,at((12,8),(12,11),(12,17),(12,19),(12,20),(12,22),(12,25),(12,26))+[d(12,27,13)],G); ax.scatter([d(12,25,17)],[5.7],marker='v',s=48,color=B,zorder=6); ax.text(d(12,25,0),5.62,'dark young',fontsize=9.5,ha='right',va='center',color=K)
win(ax,7,d(12,14,19),d(12,15,19),G); bar(ax,7,d(12,15,19),end,G); dots(ax,7,at((12,15),(12,17),(12,19),(12,20),(12,22),(12,25),(12,26))+[d(12,27,13)],G)
bar(ax,8,d(11,21,18),d(11,22,18),G,.4); dots(ax,8,at((11,22)),G); dotted(ax,8,d(11,23,0),d(11,28),G); ax.text(d(11,29),8,'not checked since',va='center',fontsize=10)
bar(ax,9,d(11,24,12),d(12,15,7),O); dotted(ax,9,d(12,15,8),end,O); dots(ax,9,at((12,2),(12,6),(12,8)),O); tri(9,d(12,3,18),'hatching, day 9'); tri(9,d(12,15,7),'first free spiderling, day 21')
bar(ax,10,d(11,26,22),d(11,29,18),O); dots(ax,10,at((11,27),(11,29)),O); dotted(ax,10,d(11,29,20),d(12,22,18),O); ax.text(d(12,2),10.34,'sheet holed and empty on 22 Dec',va='center',fontsize=10)
ax.axvline(end,color=M,ls=(0,(4,3)),lw=1.1,zorder=1); ax.text(end,-1.1,'data to 27 Dec ',ha='right',fontsize=9.5,color=M)
f.legend(handles=[Patch(color=G,label='clutch, wild'),Patch(color=O,label='clutch, indoors'),Patch(color=G,alpha=.4,label='guarded; laying date unknown'),Patch(fc='white',ec=M,hatch='////',label='laying window'),
Line2D([],[],marker='o',ls='',color=K,ms=7,label='female on nest'),Line2D([],[],marker='o',ls='',mfc='white',mew=1.6,color=K,ms=7,label='female absent, nest present'),Line2D([],[],marker='X',ls='',ms=9,color=R,label='lost'),Line2D([],[],marker='v',ls='',ms=8,color=B,label='young seen'),Line2D([],[],ls=(0,(1.5,2)),color=M,lw=2,label='not checked, or fate open')],loc='lower center',ncol=5,frameon=False,fontsize=9.5,bbox_to_anchor=(.5,0),columnspacing=1.3,handletextpad=.5)
save(f,'f23_season2627.png')

# Fig 26
f=plt.figure(figsize=(9.4,5.8)); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,1880); ax.set_ylim(1160,0); ax.axis('off')
def box(x,y,w,h,c,t,b):
    ax.add_patch(FancyBboxPatch((x+20,y+20),w-40,h-40,boxstyle='round,pad=20,rounding_size=30',fc='white',ec=c,lw=2.4,zorder=3))
    ax.text(x+w/2,y+48,t,ha='center',va='center',weight='bold',fontsize=14,color=c,zorder=4); ax.text(x+w/2,y+(h+62)/2,b,ha='center',va='center',fontsize=11,color=K,zorder=4,linespacing=1.4)
def arr(a,b,c=K,ls='-',rad=0): ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=17,lw=2,color=c,ls=ls,connectionstyle=f'arc3,rad={rad}',shrinkA=3,shrinkB=3,zorder=2))
ds=(0,(5,3))
ax.text(1145,42,'Adult males recorded in January, April–June, August and October–December',ha='center',va='center',fontsize=12,weight='bold',color=O); arr((1145,60),(1145,118),O)
box(165,120,530,232,G,'Settles at a nest site','a hollow or patch of bark,\nsometimes one used before;\nstays within about 30 cm')
box(880,120,530,232,G,'Hunts from the site','for days to weeks, day\nand night; threatens\nintruders; males visit')
box(1400,446,430,232,G,'Lays','one clutch, about 40 young,\nin a flat sac under a\nsheet of her own silk')
box(880,754,530,234,G,'Guards','young hatch at about day 9 and\nstay in the nest, under her;\nleaves for minutes at a time')
box(916,446,460,212,R,'Clutch lost','to predators (probably a\ngecko); to ants, once she had\ngone; when the bark fell')
box(165,754,530,234,B,'Brood emerges','three to five weeks after laying;\nsome spiderlings still at the\nnest two days later')
arr((695,236),(880,236)); arr((1410,272),(1580,446),rad=-.22); arr((1580,678),(1410,850),rad=-.22); arr((880,870),(695,870),ls=ds)
arr((1145,754),(1145,658),R); arr((1145,446),(1145,352),R); ax.text(1165,400,'gravid again in 1–2 weeks;\nre-lays in days to 4 weeks',ha='left',va='center',style='italic',fontsize=10.5,color=R)
arr((530,754),(890,345),B,ds,-.08); ax.text(500,520,'gravid again after\nabout a week;\nlaid within 7–12 days',ha='center',va='center',style='italic',fontsize=10.5,color=B)
arr((255,754),(255,352),M,ds); ax.text(235,550,'later: the same\nsite, sometimes\nanother spider',ha='right',va='center',style='italic',fontsize=10.5,color=M)
f.legend(handles=[Line2D([],[],color=K,lw=2,label='documented more than once'),Line2D([],[],color=K,lw=2,ls=ds,label='documented once in the wild')],loc='lower center',ncol=2,frameon=False,fontsize=11,bbox_to_anchor=(.5,.03))
save(f,'f24_cycle.jpg')
