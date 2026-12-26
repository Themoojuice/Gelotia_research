"""Fig. 28J: posture of the wild male in video 20261226_163333, from the start of the clip to the end of the mounting.
Changes were timed on a 1280-pixel copy at 5-30 frames a second; each is good to about 0.2 s. Run from the repository root."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
UP,DN,MT='#5b3a1a','#ead9bb','#33708f'
seq=[(0,14.3,UP),(14.3,17.7,DN),(17.7,32.7,UP),(32.7,41.75,DN),(41.75,71.15,UP),(71.15,81.75,DN),(81.75,91.5,UP),(91.5,103.05,DN),(103.05,109.3,UP),(109.3,127.1,DN),(128.5,175.5,MT)]
f,ax=plt.subplots(figsize=(10.4,2.25)); f.subplots_adjust(left=.015,right=.985,top=.78,bottom=.27)
for a,b,c in seq:
    ax.barh(0,b-a,left=a,height=.6,color=c,edgecolor='white',lw=1.5)
    n=b-a; ax.text((a+b)/2,0,f'{n:.0f}' if a else '>14',ha='center',va='center',fontsize=9.5,color='#222' if c==DN else 'white')
ax.annotate('runs past her and turns',(127.8,.32),(127.8,.62),ha='center',fontsize=9.5,color='#222',arrowprops=dict(arrowstyle='-',color='#666'))
ax.annotate('burst apart',(175.5,.32),(175.5,.62),ha='right',fontsize=9.5,color='#222',arrowprops=dict(arrowstyle='-',color='#666'))
ax.set_ylim(-.45,.9); ax.set_xlim(0,178); ax.set_yticks([])
for k in ('top','right','left'): ax.spines[k].set_visible(False)
ax.set_xticks(range(0,181,20)); ax.set_xlim(0,178); ax.set_xlabel('Time from start of clip (s); numbers in the bars are durations in seconds')
f.legend(handles=[Patch(color=UP,label='palps raised, first legs raised and bent'),Patch(color=DN,label='palps lowered, first legs straight in a V'),Patch(color=MT,label='mounted, facing her hind end')],loc='upper center',ncol=3,frameon=False,fontsize=9.5)
f.savefig('drafts/v6.0/fig/f28j.jpg',dpi=200,facecolor='white',pil_kwargs={'quality':92})
