"""Fig. S9: the wild male of 26 December 2026 leaves in a single movement, four consecutive frames of video 20261226_160732.
Usage: python tools/figs9_v6.0.py <folder>. The folder holds j06.jpg to j09.jpg, made with
ffmpeg -ss 4.4 -i 20261226_160732.mp4 -t 0.35 -vf scale=1920:-1 j%02d.jpg"""
import sys
from PIL import Image,ImageDraw,ImageFont
d=sys.argv[1]+'/'; F=ImageFont.truetype('arialbd.ttf',34); out=Image.new('RGB',(1920,1090),'white'); g=ImageDraw.Draw(out)
for i,n in enumerate(('j06','j07','j08','j09')):
    x,y=i%2*965,i//2*550; out.paste(Image.open(d+n+'.jpg').resize((955,537),3),(x,y)); g.rectangle((x,y,x+46,y+44),fill='white'); g.text((x+11,y+3),'ABCD'[i],fill='black',font=F)
out.save('drafts/v6.0/fig/fs9_male_leaves.jpg',quality=90)
