# gs.py: graphics for the Shorts (vertical)
from gfx import *
def flagspr(s):
    def mk():
        im=Image.new('RGBA',(1000,820),(0,0,0,0)); d=ImageDraw.Draw(im); P=[(90,170),(300,90),(520,190),(760,80),(930,240),(860,470),(910,680),(640,620),(430,740),(220,640),(70,700),(150,430)]; d.polygon(P,fill=(255,205,0,255),outline=(120,86,0,255)); d.line(P+[P[0]],fill=(120,86,0,255),width=14,joint='curve')
        for a,b in (((300,90),(380,420)),((760,80),(640,400)),((910,680),(700,470)),((220,640),(330,470))): d.line((a,b),fill=(214,160,0,255),width=20)
        return pm(im.resize((s,int(s*.82)),Image.LANCZOS))
    return memo(('flag',s),mk)
def likebtn(kind,on):   # LIKE / SUBSCRIBE button before and after the press
    def mk():
        q=2; f=font(66*q,'900'); tx={'like':'LIKE','sub':'SUBSCRIBED' if on else 'SUBSCRIBE'}[kind]; ic=100*q if kind=='like' else 0; w_=int(f.getlength(tx))+ic+110*q; h_=138*q; P=30*q
        bg={('like',0):(245,245,248),('like',1):(38,132,255),('sub',0):(255,28,28),('sub',1):(58,58,66)}[kind,int(on)]; fg=(12,12,16) if (kind,on)==('like',False) else (255,255,255)
        im=Image.new('RGBA',(w_+2*P,h_+2*P),(0,0,0,0)); s=Image.new('L',im.size,0); ImageDraw.Draw(s).rounded_rectangle((P,P+8*q,P+w_,P+h_+8*q),h_//2,fill=170); im.putalpha(s.filter(ImageFilter.GaussianBlur(10*q)))
        o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle((P,P,P+w_,P+h_),h_//2,fill=bg+(255,))
        if ic:
            x0,y0,z=P+48*q,P+24*q,.88*q; pt=lambda L:[(x0+a*z,y0+b*z) for a,b in L]; d.rounded_rectangle((x0+4*z,y0+44*z,x0+24*z,y0+94*z),4*q,fill=fg+(255,)); H_=[(34,48),(48,30),(53,8),(61,8),(66,18),(62,42),(88,42),(93,50),(87,88),(80,92),(42,92),(34,86)]; d.polygon(pt(H_),fill=fg+(255,)); d.line(pt(H_+H_[:2]),fill=fg+(255,),width=int(8*q),joint='curve')
        d.text((P+w_-55*q,P+h_/2),tx,font=f,fill=fg+(255,),anchor='rm'); im.alpha_composite(o); return pm(im.resize((im.width//q,im.height//q),Image.LANCZOS))
    return memo(('lkb',kind,on),mk)
def likesub(t0,tl,ts,cx=540,cy=1400,gap=26,k=.95,both=True,dy=260):   # the two buttons slide in, each is pressed on its spoken word
    def f(F,t):
        if t<t0: return
        a,b=likebtn('like',False).shape[1]*k,likebtn('sub',False).shape[1]*k; W_=a+gap+b if both else a; x=cx-W_/2
        for i,(kind,tp,w_) in enumerate((('like',tl,a),('sub',ts,b))[:2 if both else 1]):
            e=ease((t-t0-.07*i)/.32); u=t-tp; z=1. if u<-.09 else 1-.14*clamp((u+.09)/.09) if u<0 else 1+.13*math.exp(-u*7)*math.cos(u*16)
            X=x+w_/2; Y=cy+dy*(1-e); x+=w_+gap
            if 0<=u<.45: r=u/.45; cv2.ellipse(F,((float(X),float(Y)),(float(w_*(.9+.35*r)),float(138*k*(1.0+1.1*r))),0.),bgr((60,150,255) if kind=='like' else (255,70,60)),max(1,int(12*(1-r))),cv2.LINE_AA)
            blit(F,likebtn(kind,u>=0),X,Y,z*k,0,clamp((t-t0-.07*i)/.12))
    return f

NM={8:'BIG HANDS',7:'LONG ARMS',6:'HEIGHT',5:'JUMPING',4:'SIZE + STRENGTH',3:'FLEXIBILITY',2:'EXPLOSIVENESS',1:'SPEED'}
def upto(f,a,b): return lambda F,t: f(F,t) if a<=t<b else None
def tri(F,x,y,s,c):   # solid down arrow
    P=np.array([(x-s,y-s*.55),(x+s,y-s*.55),(x,y+s*.75)]); cv2.fillPoly(F,[np.int32((P+(0,6))*16)],(0,0,0),cv2.LINE_AA,4); cv2.fillPoly(F,[np.int32(P*16)],bgr(c),cv2.LINE_AA,4)
def full(t0,col,y=1268,txt='FULL VIDEO'):   # "FULL VIDEO" label with bouncing arrows
    tg=tag(txt,540,y,t0,col,74,BLK if sum(col)>330 else WHT)
    def f(F,t):
        if t<t0: return
        tg(F,t); b=10*math.sin((t-t0)*9); w=tw(txt,74)/2+130
        for x in (540-w,540+w): tri(F,x,y+b,38*ease((t-t0)/.25),col)
    return f
def board(t0,cur,col,hot,t1,y0=338,dy=108):   # the ranking with only this Short's rank showing; hot ranks pulse from t1 on
    def row(k,st):
        def mk():
            w,h=780,94; im=Image.new('RGBA',(w*2,h*2),(0,0,0,0)); d=ImageDraw.Draw(im); c=ACC[cur]
            d.rounded_rectangle((4,4,w*2-5,h*2-5),36,fill=c+(255,) if st==1 else (62,20,24,255) if st==2 else (20,21,28,255),outline=(255,255,255,255) if st==1 else (255,72,72,255) if st==2 else (66,68,82,255),width=8 if st else 5)
            f=font(124,'900'); d.text((100,h),str(k),font=f,fill=(10,10,14,255) if st==1 else WHT+(255,) if st==2 else (128,130,146,255),anchor='mm')
            if st==1: q=fit(NM[k],108,1240); d.text((210,h),NM[k],font=font(q,'900'),fill=(10,10,14,255),anchor='lm')
            else: d.text((210,h-4),'?  ?  ?  ?  ?',font=font(100,'900'),fill=(255,96,96,255) if st==2 else (84,86,102,255),anchor='lm')
            return pm(im.resize((w,h),Image.LANCZOS))
        return memo(('row',k,st,cur),mk)
    def f(F,t):
        u=t-t0
        if u<0: return
        blit(F,T('EVERY PHYSICAL ADVANTAGE',56,WHT,False,sh=.7),540,206,1,0,clamp(u/.15)); blit(F,T('IN THE NFL, RANKED',56,col,False,sh=.7),540,268,1,0,clamp(u/.15))
        for k in sorted(range(1,9),key=lambda k:(k in hot,k==cur)):
            e=ease((u-.025*k)/.26); on=t>=t1 and k in hot; st=1 if k==cur else 2 if on else 0; z=1.04 if k==cur else 1+.035*(.5+.5*math.sin((t-t1)*11-k*.9)) if on else 1
            blit(F,row(k,st),540-1000*(1-e)*(1 if k%2 else -1),y0+(k-1)*dy+47,z,0,1)
    return f
def chase(t0,tg,t1):   # from above: Baker with the ball, Metcalf ten yards behind and closing (a sketch)
    PX=46.
    def dot(F,x,y,c,s,fc,r=74): cv2.circle(F,(int(x),int(y)),r+10,(0,0,0),-1,cv2.LINE_AA); cv2.circle(F,(int(x),int(y)),r,bgr(c),-1,cv2.LINE_AA); cv2.circle(F,(int(x),int(y)),r,(255,255,255),6,cv2.LINE_AA); blit(F,T(s,int(r*1.0),fc,False,sh=0),x,y+2)
    def f(F,t):
        u=t-t0
        if u<0: return
        F[:]=bgr((16,74,38)); s=(u*21*PX)%(10*PX)
        for i in range(-1,5): y=s+i*10*PX; rect(F,0,y,W,y+5*PX,(20,86,45)); line(F,(0,y),(W,y),(215,235,220),7); line(F,(0,y+5*PX),(W,y+5*PX),(120,165,132),4)
        for x in (400,680):
            for j in range(-10,50): yy=s+j*PX; line(F,(x-14,yy),(x+14,yy),(150,190,160),4)
        g=10*PX*(1-.42*eio((t-tg)/max(.1,t1-tg))); yb=470; ym=yb+g+60; wx=8*math.sin(u*14)
        for k in range(1,7): cv2.circle(F,(540-int(wx),int(ym+36*k)),int(60-7*k),bgr((70,190,70)),3,cv2.LINE_AA)
        dot(F,540+wx,yb,(151,35,63),'32',WHT); dot(F,540-wx,ym,(110,220,60),'14',(10,20,40)); a=clamp((t-tg+.5)/.2)
        if a>0:
            x=690; line(F,(x,yb),(x,yb+(ym-yb)*a),WHT,10,8)
            for y in (yb,yb+(ym-yb)*a): line(F,(x-30,y),(x+30,y),WHT,10,8)
            blit(F,T('10 YARDS',62,(255,222,0),stroke=10),x+18,(yb+ym)/2,1,0,a,0)
        blit(F,T('BAKER',58,WHT,False,stroke=9),540-190,yb,1,0,1,1.,.5) ; blit(F,T('METCALF',58,(150,240,90),False,stroke=9),540-110,ym,1,0,1,1.,.5)
        v=memo('chv',lambda:np.repeat((np.clip(np.minimum(np.arange(H)/220,(H-np.arange(H))/620),0,1)*255).astype(np.uint8)[:,None,None],3,2).repeat(W,1)); cv2.multiply(F,v,F,1/255.)
    return f
def rounds(t0,t1,col):   # seven rounds of the draft, the last one lights up
    P=[(180+240*i,470) for i in range(4)]+[(300+240*i,740) for i in range(3)]
    def f(F,t):
        u=t-t0
        if u<0: return
        blit(F,T('NFL DRAFT ROUND',72,WHT,False,sh=.6),540,270); n=min(7,int(u/((t1-t0)/7))+1)
        for i,(x,y) in enumerate(P):
            on=i+1==n; done=t>=t1; bg=done and i==6; c=col if (on and not done) or bg else (34,36,46); z=1.22+.12*max(0,1-(t-t1)/.25) if bg else 1; blit(F,box(200,230,26,c,255,WHT if bg else (84,86,102),6),x,y,z); blit(F,T(str(i+1),160,WHT if bg or on else (122,124,140),sh=0),x,y,z)
    return f
def topspeed(t0,ta,tb,col):   # Metcalf against the mystery man (own chart, bars start at 20 mph and say so)
    def f(F,t):
        u=t-t0
        if u<0: return
        blit(F,T('TOP SPEED',110,WHT,sh=.7),540,230,1,0,clamp(u/.15))
        for i,(nm_,v,c,a,fg) in enumerate((('D.K. METCALF',22.64,(110,220,60),ta,(10,16,10)),('? ? ? ? ?',23.24,(255,58,58),tb,WHT))):
            q=t-a
            if q<0: continue
            y=520+300*i; k=ease(q/.7); x0=130; w=(v-20)/3.4*800*k; blit(F,T(nm_,84,WHT if not i else (255,110,110),False,sh=.8),x0,y-118,1,0,clamp(q/.12),0); rect(F,x0,y-60,x0+800,y+70,(18,18,24)); rect(F,x0,y-60,x0+w,y+70,c); blit(F,T(f'{20+(v-20)*k:.2f}',120,fg,False,900,sh=0),x0+w-8,y+8,1+(.10*max(0,1-abs(q-.72)/.1)),0,1,1.); blit(F,T('MPH',50,fg,False,900,sh=0),x0+22,y+8,1,0,clamp((q-.35)/.2),0)
        blit(F,T('bars start at 20 mph',32,(170,172,186),False,700,sh=.3),130,926,1,0,clamp(u/.3),0); blit(F,T('WHO IS IT?',150,(255,222,0),stroke=12),540,1070,back((t-tb-.35)/.2) if t>tb+.35 else 0,-3)
    return f
