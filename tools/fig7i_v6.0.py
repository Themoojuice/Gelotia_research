"""Fig. 7I: palp posture of male H in clips 875, 881 and 927 (875 and 881 rescored from the exported files, 25 Dec 2026)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
A,B,C='#5b3a1a','#b07a3c','#ead9bb'
rows=[('Clip 875 (28 s)',[(0,11,A),(11,24,B),(24,28,None)]),('Clip 881 (11.6 s)',[(0,2.7,A),(2.7,6.3,None),(6.3,11.6,A)]),('Clip 927 (51 s)',[(0,13.6,C),(13.6,32.5,B),(32.5,43.6,C),(43.6,51,B)])]
f,ax=plt.subplots(figsize=(10.4,3)); f.subplots_adjust(left=.13,right=.99,top=.8,bottom=.2)
for y,(n,s) in enumerate(rows):
    for a,b,c in s: ax.barh(y*1.15,b-a,left=a,height=.42,color=c or 'white',hatch=None if c else '///',edgecolor='white' if c else '#999',lw=1.5)
L='#33708f'
for y,a,b,t in ((1,0,2.7,'one leg vertical in the picture'),(1,6.3,11.6,''),(2,0,51,'leg I forward, raised')):
    ax.plot([a,b],[y*1.15+.29]*2,color=L,lw=2.5,solid_capstyle='butt')
    ax.text(a+.3,y*1.15+.34,t,color=L,va='top',fontsize=9)
ax.set_yticks([0,1.15,2.3],[r[0] for r in rows]); ax.set_ylim(2.95,-.35); ax.set_xlim(0,52); ax.tick_params(axis='y',length=0)
for k in ('top','right','left'): ax.spines[k].set_visible(False)
ax.set_xlabel('Time from start of clip (s)')
f.legend(handles=[Patch(color=A,label='both palps raised'),Patch(color=B,label='one raised, the other forward or lowered'),Patch(color=C,label='palps lowered, forward'),Patch(fc='white',ec='#999',hatch='///',label='not visible or out of focus')],loc='upper center',ncol=4,frameon=False,fontsize=9.5)
f.savefig('drafts/v6.0/fig/f06i.jpg',dpi=200,facecolor='white',pil_kwargs={'quality':92})
