import subprocess,io
from PIL import Image,ImageDraw,ImageFont
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';fo=lambda n:ImageFont.truetype(B,n)
D='/mnt/user-data/uploads/Gelotia_vids/Gelotia_vids/boxingDay_Amazement_AI/20261226_%s_ai.mp4'
def fr(c,t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',D%c,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
Y,Cn=(255,210,0),(120,225,255)
# face to face
f=fr('154739',4.5);W=1900;main=f.resize((W,W*9//16),Image.LANCZOS);k=W/2560
C=Image.new('RGB',(W,main.height+760),(18,18,20));C.paste(main,(0,0));d=ImageDraw.Draw(C)
def box(x,y,w,h,col,px,t):
    d.rectangle([x*k,y*k,(x+w)*k,(y+h)*k],outline=col,width=5)
    im=f.crop((x,y,x+w,y+h)).resize((940,940*h//w),Image.LANCZOS);C.paste(im,(px,main.height+16));d.rectangle([px,main.height+16,px+939,main.height+16+im.height],outline=col,width=6)
    d.text((px+6,main.height+im.height+28),t,font=fo(30),fill=col)
box(270,200,500,360,Y,0,'Him: black palps pointing at her');box(1580,950,500,360,Cn,960,'Orange girl: face turned to him')
d.rectangle([0,0,560,48],fill=(0,0,0));d.text((10,6),'26 Dec 2026, 15:47:43',font=fo(32),fill='white')
C.save('out/02_face_to_face_1547.jpg',quality=90)
# waving
L=[('155611',2.4,'15:56:13'),('155611',5.2,'15:56:16'),('155611',9.8,'15:56:21'),('155611',21.6,'15:56:33'),('155611',28,'15:56:39'),('155649',4,'15:56:53, stopped')]
ims=[]
for c,t,l in L:
    i=fr(c,t);w,h=i.size
    if h>w:i=i.crop((0,0,w,int(w*1.1)))
    i=i.resize((630,630*i.height//i.width),Image.LANCZOS);q=ImageDraw.Draw(i);q.rectangle([0,0,360,46],fill=(0,0,0));q.text((8,6),l,font=fo(30),fill='white');ims.append(i)
h=max(i.height for i in ims);S=Image.new('RGB',(1910,2*h+10),(18,18,20))
for n,i in enumerate(ims):S.paste(i,(640*(n%3),(h+10)*(n//3)))
S.save('out/03_her_waving_1556.jpg',quality=90);print(C.size,S.size)
