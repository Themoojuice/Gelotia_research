"""Fig. S8: the female of nest Y facing the male (15:47:44) and moving her palps (15:56), 26 December 2026.
A-C from a 4K frame of 20261226_154739 (5 s); D-G from the same clip (20.50, 20.57, 20.67, 20.73 s, 1920 px wide), its upper left 1500 x 1060 px; H-K from 20261226_155611 (0.5, 1.0, 2.0, 2.5 s, 1080 px wide).
Usage: python tools/figs8_v6.0.py <folder with 154739_5.jpg, w02.jpg, w03.jpg, w05.jpg, w06.jpg, b10.jpg, b12.jpg, b15.jpg, b17.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont
d=sys.argv[1]+'/'; F=ImageFont.truetype('arialbd.ttf',38); W=1920
a=Image.open(d+'154739_5.jpg'); k=a.width/3840
M=(410,305,1155,840); Y=(2370,1430,3115,1965)
out=Image.new('RGB',(W,1080+10+680+10+2*685+620),'white'); D=ImageDraw.Draw(out)
def lab(t,x,y): D.rectangle((x,y,x+46,y+48),fill='white'); D.text((x+10,y+3),t,fill='black',font=F)
out.paste(a.resize((1920,1080),3),(0,0))
for b,l in ((M,'B'),(Y,'C')):
    q=[v/2 for v in b]; D.rectangle(q,outline='white',width=4); lab(l,int(q[0]),int(q[1])-48)
for i,b in enumerate((M,Y)): out.paste(a.crop([int(v*k) for v in b]).resize((955,680),3),(i*965,1090)); lab('BC'[i],i*965,1090)
lab('A',0,0)
for i,n in enumerate(('b10','b12','b15','b17')):
    X,Y0=i%2*965,1780+i//2*685; out.paste(Image.open(d+n+'.jpg').crop((0,0,1500,1060)).resize((955,675),3),(X,Y0)); lab('DEFG'[i],X,Y0)
C={'w02':(330,380,1010,1290),'w03':(400,250,1080,1160),'w05':(20,300,700,1210),'w06':(200,300,880,1210)}
for i,(n,c) in enumerate(C.items()):
    im=Image.open(d+n+'.jpg').crop(c).resize((463,620),3); x=round(i*485.6); out.paste(im,(x,3150)); lab('HIJK'[i],x,3150)
out.save('drafts/v6.0/fig/fs8_facing_and_waving.jpg',quality=88)
