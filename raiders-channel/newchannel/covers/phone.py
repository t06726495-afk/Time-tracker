# phone.py: saves every cover at 1280x720, then shows them at phone size (168 and 120 px wide) with YouTube's time badge drawn on, in dark, black and white, and light
import os
from PIL import Image,ImageDraw,ImageFont
R=os.environ.get('WORK','.').rstrip('/')+'/'; N={'L1':'Lost_Everything_cover_A_zero_NFL_games','L2':'Lost_Everything_cover_B_one_face','P1':'Number_1_Pick_cover_A_76_sacks','P2':'Number_1_Pick_cover_B_he_went_first','O3':'Outsmarted_cover_A_banned','O2':'Outsmarted_cover_B_12_men'}
os.makedirs(R+'send/covers',exist_ok=True)
for k,n in N.items(): Image.open(R+f'thumb/out/{k}.jpg').convert('RGB').resize((1280,720),Image.LANCZOS).save(R+f'send/covers/{n}.jpg',quality=93,subsampling=0,optimize=True)
S=Image.new('RGB',(1180,500),(15,15,15)); d=ImageDraw.Draw(S); d.rectangle((0,310,1180,500),fill=(250,250,250)); ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',11)
def tile(a,x,y,w):
    h=round(w*9/16); S.paste(a.resize((w,h),Image.LANCZOS).convert('RGB'),(x,y)); b=(x+w-38,y+h-20,x+w-4,y+h-4); d.rounded_rectangle(b,radius=3,fill=(20,20,20)); d.text((b[0]+3,b[1]+1),'12:34',font=ft,fill='white')
for i,n in enumerate(N.values()):
    a=Image.open(R+f'send/covers/{n}.jpg'); x=12+i*192; tile(a,x,10,168); tile(a,x,114,120); tile(a.convert('L'),x,194,168); tile(a,x,320,168); tile(a,x,424,120)
S.resize((1770,750),Image.LANCZOS).save(R+'thumb/out/phone.png')
