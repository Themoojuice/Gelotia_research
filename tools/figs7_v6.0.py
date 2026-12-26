"""Fig. S7: the black dash inside the right rear eye of the male of tree 3, 23 and 26 December 2026.
Panel A is cut from reports/raised_palps_2026-12-24/male_eye_dash_23_and_26_dec.jpg (branch claude/raised-palps-2026-12-24, video 20261223_104125);
B-F from 4K frames of 20261223_183232 (10 s), _184250 (24, 45 s) and 20261226_163333 (37, 74 s). Usage: python tools/figs7_v6.0.py <folder of frames>"""
import sys
from PIL import Image, ImageDraw, ImageFont
d=sys.argv[1]+'/'; F=ImageFont.truetype('arial.ttf',30); N=640
P=[('A  23 Dec, 10:41, near the nest',None,None,None),('B  23 Dec, 18:32, on the nest','n1',(1248,900),(1360,898)),('C  23 Dec, 18:43, on the nest','n2',(1416,888),(1500,837)),
('D  23 Dec, 18:43, on the nest','n3',(1152,576),(1271,424)),('E  26 Dec, 16:34, courting','m37',(1512,1152),(1616,1124)),('F  26 Dec, 16:34, courting','m74',(1416,690),(1519,640))]
W=Image.new('RGB',(3*N+20,2*(N+50)),'white'); D=ImageDraw.Draw(W)
for i,(t,f,c,m) in enumerate(P):
    X,Y=i%3*(N+10),i//3*(N+50)
    if f is None: im=Image.open(d+'male_eye_dash_23_and_26_dec.jpg').crop((0,60,490,550)).resize((N,N),3)
    else:
        x,y=c; im=Image.open(d+f+'.jpg').crop((x-330,y-330,x+330,y+330)).resize((N,N),3)
    W.paste(im,(X,Y+45)); D.text((X+4,Y+6),t,fill='black',font=F)
    if m:
        k=N/660; a,b=X+(m[0]-c[0]+330)*k,Y+45+(m[1]-c[1]+330)*k; D.ellipse((a-48,b-48,a+48,b+48),outline='yellow',width=4)
W.save('drafts/v6.0/fig/fs7_male_mark.jpg',quality=90)
