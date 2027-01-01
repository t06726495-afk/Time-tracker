# sheet.py: two pictures for a quick look. 1) the covers sent before next to the new A and B. 2) our A covers next to real videos on the same topic (needs study/topic.json from a study)
import os,json
from PIL import Image,ImageDraw,ImageFont
R=os.environ.get('WORK','.').rstrip('/')+'/'; C=R+'send/covers/'; P=R+'send/covers_first_try/'; f=lambda s,b='Bold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',s)
def tile(S,p,x,y,w,r=20,badge=False):
    h=round(w*9/16); a=Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS); m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255); S.paste(a,(x,y),m.resize((w,h),Image.LANCZOS))
    if badge: d=ImageDraw.Draw(S); d.rounded_rectangle((x+w-82,y+h-42,x+w-10,y+h-10),7,fill=(18,18,18)); d.text((x+w-46,y+h-26),'12:34',font=f(22),fill='white',anchor='mm')
    return h
rows=[('7 College Football Stars Who Lost Everything Before the NFL','Lost_Everything_cover_A_zero_NFL_games','Lost_Everything_A_draft_hat','Lost_Everything_B_three_players'),('Why Your Team Doesn’t Want the #1 Pick','Number_1_Pick_cover_A_76_sacks','Number_1_Pick_A_76_sacks','Number_1_Pick_B_he_went_first'),('Every Time Someone Outsmarted College Football','Outsmarted_cover_A_banned','Outsmarted_A_banned','Outsmarted_B_12_men')]
w=760; h=round(w*9/16); S=Image.new('RGB',(48+3*(w+36)+12,40+56+3*(h+104)),(15,15,15)); d=ImageDraw.Draw(S)
for i,(t,c) in enumerate((('SENT EARLIER',(150,150,150)),('NEW A  (my pick)',(95,220,130)),('NEW B  (backup)',(240,240,240)))): d.text((48+i*(w+36),40),t,font=f(36),fill=c)
for j,(t,o,a,b) in enumerate(rows):
    y=96+j*(h+104); tile(S,P+o+'.jpg',48,y,w); tile(S,C+a+'.jpg',48+w+36,y,w); tile(S,C+b+'.jpg',48+2*(w+36),y,w); d.text((48,y+h+20),t,font=f(34),fill=(235,235,235))
S.save(R+'send/Covers_v2_overview.jpg',quality=92); print(S.size)
if os.path.exists(R+'study/topic.json'):
    O=json.load(open(R+'study/topic.json')); want={'lost':['Stark Raving Sports','FootballLore','Tapes & Numbers'],'pick':['TPS','FieldFlix','ThatsGoodSports'],'out':['Ding Productions','Steez Breakdowns','Troybert']}
    w=590; h=round(w*9/16); S=Image.new('RGB',(36+4*(w+24)+12,36+3*(h+128)),(15,15,15)); d=ImageDraw.Draw(S)
    for j,((t,_,a,_b),k) in enumerate(zip(rows,('lost','pick','out'))):
        L=[next(e for e in O[k] if e['ch']==c) for c in want[k]]; it=[(R+'study/im/'+e['id']+'.jpg',e['t'],f"{e['ch']}   {e['v']/1e6:.1f}M views" if e['v']>=1e6 else f"{e['ch']}   {e['v']/1000:.0f}K views") for e in L]; it.insert(1,(C+a+'.jpg',t,'OURS'))
        for i,(p,t2,c) in enumerate(it):
            x=36+i*(w+24); y=36+j*(h+128); tile(S,p,x,y,w,16,True); q=t2
            while f(26).getlength(q)>w-6: q=q[:-2]
            d.text((x,y+h+14),q,font=f(26),fill=(240,240,240)); d.text((x,y+h+52),c,font=f(24,'Bold' if c=='OURS' else 'Regular'),fill=(95,220,130) if c=='OURS' else (165,165,165))
    S.save(R+'send/Covers_v2_next_to_real_videos.jpg',quality=92); print(S.size)
