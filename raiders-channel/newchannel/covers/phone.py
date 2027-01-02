# phone.py: saves every cover at 1280x720, then shows them at phone size (168 and 120 px wide) with YouTube's time badge drawn on, in dark, black and white, and light
import os
from PIL import Image,ImageDraw,ImageFont
R=os.environ.get('WORK','.').rstrip('/')+'/'; V=R+'lvl/v3/'; N={'lost_A':'Lost_Everything_A_zero_NFL_games','lost_B':'Lost_Everything_B_done_at_23','pick_A':'Number_1_Pick_A_he_went_first','pick_B':'Number_1_Pick_B_its_a_trap','outsmarted_A':'Outsmarted_A_banned','outsmarted_B':'Outsmarted_B_12_men'}
os.makedirs(R+'send/covers',exist_ok=True)
for k,n in N.items(): Image.open(V+f'{k}.png').convert('RGB').resize((1280,720),Image.LANCZOS).save(R+f'send/covers/{n}.jpg',quality=94,subsampling=0,optimize=True)
S=Image.new('RGB',(1180,500),(15,15,15)); d=ImageDraw.Draw(S); d.rectangle((0,310,1180,500),fill=(250,250,250)); ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',11)
def tile(a,x,y,w):
    h=round(w*9/16); S.paste(a.resize((w,h),Image.LANCZOS).convert('RGB'),(x,y)); b=(x+w-38,y+h-20,x+w-4,y+h-4); d.rounded_rectangle(b,radius=3,fill=(20,20,20)); d.text((b[0]+3,b[1]+1),'12:34',font=ft,fill='white')
for i,n in enumerate(N.values()):
    a=Image.open(R+f'send/covers/{n}.jpg'); x=12+i*192; tile(a,x,10,168); tile(a,x,114,120); tile(a.convert('L'),x,194,168); tile(a,x,320,168); tile(a,x,424,120)
S.resize((1770,750),Image.LANCZOS).save(V+'phone.png'); print({n:os.path.getsize(R+f'send/covers/{n}.jpg')//1024 for n in N.values()})
