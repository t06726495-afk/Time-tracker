# mix.py OUT img:title:time ... : our covers in between the user's eight example covers, same size and page look
import sys,os
from PIL import Image,ImageDraw,ImageFont
B=os.environ.get('WORK','.').rstrip('/')+'/lvl/'; R=Image.open(B+'refs.png').convert('RGB'); I='/usr/share/fonts/opentype/inter/'
box=[(10,10),(670,10),(1330,10),(1990,10),(10,570),(670,570),(1330,570),(1990,570)]; refs=[R.crop((x,y,x+640,y+500)) for x,y in box]
def card(p,t,tm):
    im=Image.new('RGB',(640,500),'white'); a=Image.open(p).convert('RGB').resize((618,348),Image.LANCZOS); m=Image.new('L',(618*3,348*3),0); ImageDraw.Draw(m).rounded_rectangle((0,0,618*3-1,348*3-1),66,fill=255); im.paste(a,(8,0),m.resize((618,348),Image.LANCZOS))
    d=ImageDraw.Draw(im); f=ImageFont.truetype(I+'Inter-SemiBold.otf',25); w=d.textlength(tm,font=f)+20; d.rounded_rectangle((616-w,300,616,338),9,fill=(18,18,18)); d.text((616-w+10,304),tm,font=f,fill='white')
    d.ellipse((12,374,82,444),fill=(70,70,76)); ft=ImageFont.truetype(I+'Inter-Medium.otf',30); L=[];c=''
    for x in t.split():
        if d.textlength((c+' '+x).strip(),font=ft)>480: L.append(c); c=x
        else: c=(c+' '+x).strip()
    L.append(c)
    for i,x in enumerate(L[:2]): d.text((102,366+i*42),x,font=ft,fill=(16,16,16))
    d.text((102,366+len(L[:2])*42+4),'our cover',font=ImageFont.truetype(I+'Inter-Regular.otf',26),fill=(100,100,100)); return im
ours=[card(*x.split('|')) for x in sys.argv[2:]]
order=[refs[0],ours[0],refs[2],refs[3],refs[4],refs[5],ours[1],refs[6],ours[2],refs[7],refs[1]]+ours[3:]
C=4; n=len(order); S=Image.new('RGB',(C*640+(C+1)*14,-(-n//C)*500+(-(-n//C)+1)*14),'white')
for i,c in enumerate(order): S.paste(c,(14+i%C*654,14+i//C*514))
S.save(sys.argv[1]); print(S.size)
