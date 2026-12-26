import pickle,numpy as np,cv2,subprocess,io
from PIL import Image,ImageDraw,ImageFont
B,S=pickle.load(open('mos.pkl','rb'))
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';fo=lambda n:ImageFont.truetype(F,n)
M=Image.open('mosaic.jpg').convert('RGB')
D='/mnt/user-data/uploads/Gelotia_vids/Gelotia_vids/boxingDay_Amazement_AI/20261226_%s_ai.mp4'
def crop(c,t,x,y,w,h,W=620):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',D%c,'-frames:v','1','-vf',f'crop={w}:{h}:{x}:{y}','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB').resize((W,W*h//w),Image.LANCZOS)
# (sex, clip, frame t, head px, label)
P=[('f','162117',39,(860,598),'16:21:56'),('f','162624',81,(1050,535),'16:27:45'),
('m','161532',29,(1389,830),'16:16:01'),('m','161532',51,(1251,483),'16:16:23'),('m','162117',2,(1088,612),'16:21:19'),('m','162117',62,(1290,522),'16:22:19'),
('m','162441',10,(882,711),'16:24:51'),('m','162624',60,(1110,600),'16:27:24'),('m','162624',132,(920,600),'16:28:36'),('m','162852',14,(1365,780),'16:29:06')]
ks=list(S);pos=[]
for s,c,t,h,l in P:
    k=min((q for q in ks if q[0]==c),key=lambda q:abs(q[1]-t));p=(B@S[k]@[*h,1])[:2];pos.append((s,l,p));print(s,l,p.round())
W0,H0=M.size
Can=Image.new('RGB',(W0+760,H0),(18,18,20));Can.paste(M,(0,0));d=ImageDraw.Draw(Can)
mp=[p for s,l,p in pos if s=='m']
for a,b in zip(mp,mp[1:]):
    n=int(np.hypot(*(b-a))/22)+1
    for i in range(0,n,1):
        q=a+(b-a)*(i+.5)/n;d.ellipse([q[0]-4,q[1]-4,q[0]+4,q[1]+4],fill=(255,210,0))
def tag(p,l,col,side):
    f=fo(30);w=d.textlength(l,font=f);x=p[0]+26 if side>0 else p[0]-w-26
    d.rectangle([x-6,p[1]-20,x+w+6,p[1]+20],fill=(0,0,0));d.text((x,p[1]-17),l,font=f,fill=col)
sides={'16:16:01':1,'16:16:23':-1,'16:21:19':-1,'16:22:19':1,'16:24:51':1,'16:27:24':1,'16:28:36':-1,'16:29:06':1,'16:21:56':1}
for s,l,p in pos:
    col=(255,210,0) if s=='m' else (120,225,255);r=13
    d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],outline=(0,0,0),width=9);d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],outline=col,width=5)
    if l in sides:tag(p,('she ' if s=='f' else '')+l,col,sides[l])
u=47*.55*10;d.rectangle([40,H0-70,40+u,H0-58],fill='white');d.text((40,H0-52),'10 of her body lengths',font=fo(26),fill='white')
X=W0+80
def put(y,im,t1,t2,col,p):
    Can.paste(im,(X,y));d.rectangle([X,y,X+im.width-1,y+im.height-1],outline=col,width=5)
    d.text((X,y+im.height+8),t1,font=fo(30),fill=col);d.text((X,y+im.height+46),t2,font=fo(25),fill=(225,225,225))
    d.line([X,y+im.height//2,p[0]+16,p[1]],fill=col,width=3)
g={l:p for s,l,p in pos}
put(40,crop('162117',43,650,350,600,430),'Orange girl, 16:22:00','Back to him, palps and a front leg going',(120,225,255),g['16:21:56'])
put(620,crop('162624',44,800,400,500,358),'Him, 16:27:08','About 16 of her body lengths below',(255,210,0),g['16:27:24'])
put(1500,crop('162117',26,1100,650,600,430),'Him, 16:21:43','About 75 to 80 body lengths below her',(255,210,0),g['16:21:19'])
put(2120,crop('161532',51,850,300,600,430),'Him, 16:16:23','On the moss at the foot of the map',(255,210,0),g['16:16:23'])
Can.save('out/01_the_climb_bark_map.jpg',quality=90);print(Can.size)
