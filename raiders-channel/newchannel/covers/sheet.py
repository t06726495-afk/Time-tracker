# sheet.py: old covers next to the new ones, with the video titles under them
import os
from PIL import Image,ImageDraw,ImageFont
R=os.environ.get('WORK','.').rstrip('/')+'/'; C=R+'send/covers/'
fn=lambda k,s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{k}.otf',s)
rows=[('7 College Football Stars Who Lost Everything Before the NFL',R+'lost/ed/coverC.jpg','Lost_Everything_cover_A_zero_NFL_games','Lost_Everything_cover_B_one_face'),('Why Your Team Doesn’t Want the #1 Pick',R+'two/covers/onepick_A.jpg','Number_1_Pick_cover_A_76_sacks','Number_1_Pick_cover_B_he_went_first'),('Every Time Someone Outsmarted College Football',R+'two/covers/outsmarted_A.jpg','Outsmarted_cover_A_banned','Outsmarted_cover_B_12_men')]
w=760; h=428; g=36; m=48; top=96; rh=h+104; S=Image.new('RGB',(m*2+w*3+g*2,top+rh*3+10),(15,15,15)); d=ImageDraw.Draw(S)
for i,(t,c) in enumerate((('OLD',(150,150,150)),('NEW A  (my pick)',(110,220,130)),('NEW B  (backup)',(235,235,235)))): d.text((m+i*(w+g),34),t,font=fn('Bold',38),fill=c)
def put(p,x,y):
    a=Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS); k=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(k).rounded_rectangle((0,0,w*2-1,h*2-1),radius=44,fill=255); S.paste(a,(x,y),k.resize((w,h),Image.LANCZOS))
for r,(t,o,a,b) in enumerate(rows):
    y=top+r*rh
    for i,p in enumerate((o,C+a+'.jpg',C+b+'.jpg')): put(p,m+i*(w+g),y)
    d.text((m,y+h+18),t,font=fn('Bold',34),fill=(240,240,240))
S.save(R+'send/New_covers_old_vs_new.jpg',quality=92); print(S.size)
