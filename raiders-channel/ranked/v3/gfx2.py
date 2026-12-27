# gfx2.py: small drawn story graphics for the long version
from gfx import *
def board(t0,t1,t2,col):   # draft board: one name gets crossed out and slides off
    def f(F,t):
        u=t-t0
        if u<0: return
        blit(F,box(900,640,26,(16,17,23),246,(80,82,96),4),1000,500,1,0,clamp(u/.15)); blit(F,T('DRAFT BOARD',64,col,False,sh=0),1000,240)
        for i in range(5):
            y=335+i*96; e=ease((u-.08*i)/.3)
            if i!=2: blit(F,box(int(780),74,12,(42,44,56),255),1000+300*(1-e),y,1,0,e); blit(F,T(str(i+1),40,(150,152,165),False,sh=0),650,y,1,0,e); blit(F,box((420,360,0,500,330)[i],22,11,(92,95,112),255),720,y,1,0,e,0)
            else:
                q=clamp((t-t2)/.55)**2; x=1000+1500*q; blit(F,box(780,74,12,(236,232,220),255),x,y+160*q,1,14*q,e); blit(F,T('KENNY PICKETT, QB',44,(20,20,26),False,sh=0),x,y+2+160*q,1,14*q,e)
                if t>t1 and q==0: line(F,(640,y+4),(640+720*ease((t-t1)/.25),y-4),(235,40,40),14)
    return f
def scatter(t0,t1,col):   # hand size vs passing: a shape, not real data, and it says so
    R=np.random.default_rng(12); P=[(R.uniform(.05,.95),float(np.clip(R.normal(.5,.2),.06,.94))) for _ in range(64)]
    def f(F,t):
        u=t-t0
        if u<0: return
        x0,x1,y0,y1=330,1190,170,800; line(F,(x0,y0),(x0,y1),WHT,7); line(F,(x0,y1),(x1,y1),WHT,7); blit(F,T('HAND SIZE  →',44,WHT,False,800),(x0+x1)/2,y1+48); blit(F,T('PASSING  →',44,WHT,False,800),x0-52,(y0+y1)/2,1,-90)
        for i,(a,b) in enumerate(P):
            q=u-.2-.022*i
            if q>0: cv2.circle(F,(int(x0+a*(x1-x0)),int(y1-b*(y1-y0))),max(1,int(13*back(q/.2,2.4))),bgr(col),-1,cv2.LINE_AA)
        if t>t1: k=ease((t-t1)/.5); line(F,(x0+10,(y0+y1)/2),(x0+10+(x1-x0-20)*k,(y0+y1)/2),(255,60,60),12,7)
        blit(F,T('sketch of the idea, not the real data points',26,(180,182,194),False,700),x0,y1+100,1,0,.9,0)
    return f
def reach(t0,t1,ca,cb):   # long arm lands, short arm doesn't
    def f(F,t):
        u=t-t0
        if u<0: return
        e=1-ease(u/.35); xa,xb=520-500*e,1440+500*e; ya,yb=430,600; k=back((u-.25)/.35,1.2) if u>.25 else 0; q=eio((t-t1)/.35)*(1+.05*math.sin((t-t1)*16)) if t>t1 else 0
        for x,c in ((xa,ca),(xb,cb)): cv2.ellipse(F,(int(x),900),(190,300),0,180,360,bgr(tuple(int(v*.72) for v in c)),-1,cv2.LINE_AA); cv2.circle(F,(int(x),470),118,(8,8,12),-1,cv2.LINE_AA); cv2.circle(F,(int(x),470),108,bgr(c),-1,cv2.LINE_AA)
        A=(xa+110,680); B=(xb-150,790); L=(A[0]+(xb-150-A[0])*k,A[1]-40*k); line(F,A,L,ca,64,12); k and cv2.circle(F,(int(L[0]),int(L[1])),50,bgr(ca),-1,cv2.LINE_AA)
        M=(B[0]-(B[0]-(xa+400))*.72*q,B[1]+10*q)
        if q: line(F,B,M,cb,64,12); cv2.circle(F,(int(M[0]),int(M[1])),50,bgr(cb),-1,cv2.LINE_AA)
        if u>.5: blit(F,T('I CAN TOUCH YOU',88,WHT,glow=ca),1000,135,back((u-.5)/.2),0,1 if t<t1 else .35)
        if t>t1+.1: blit(F,T("YOU CAN'T TOUCH ME",88,WHT,glow=(255,60,60)),1000,250,back((t-t1-.1)/.2))
    return f
def fridge(cx,cy,t0,h=560):   # a refrigerator with hands
    def mk():
        im=Image.new('RGBA',(620,1000),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((60,20,560,950),46,fill=(214,220,230,255),outline=(20,22,30,255),width=14); d.line((60,360,560,360),fill=(20,22,30,255),width=12); d.rounded_rectangle((110,190,140,320),12,fill=(70,76,90,255)); d.rounded_rectangle((110,420,140,650),12,fill=(70,76,90,255)); d.rectangle((90,950,170,985),fill=(20,22,30,255)); d.rectangle((450,950,530,985),fill=(20,22,30,255)); d.text((330,660),'87',font=font(250,'900'),fill=(22,38,78,255),anchor='mm'); return pm(im.resize((int(h*.62),h),Image.LANCZOS))
    B=memo(('fridge',h),mk); Hn=handspr(int(h*.46),(255,120,90))
    def f(F,t):
        u=t-t0
        if u<0: return
        k=back(u/.28); w_=math.sin(t*7)*8; blit(F,Hn[:,::-1].copy(),cx-h*.44,cy-h*.10,k,-24+w_); blit(F,Hn,cx+h*.44,cy-h*.10,k,24-w_); blit(F,B,cx,cy,k,2*math.sin(t*5))
    return f
def rounds(t0,t1,col):   # seven rounds of the draft, last one lights up
    def f(F,t):
        u=t-t0
        if u<0: return
        n=min(7,int((u)/((t1-t0)/7))+1)
        for i in range(7):
            on=i+1==n; done=t>=t1; big_=done and i==6; c=col if (on and not done) or big_ else (40,42,54); x=330+i*212; blit(F,box(178,220,24,c,255,WHT if big_ else (90,92,108),5),x,470,1.18+.1*max(0,1-(t-t1)/.25) if big_ else 1); blit(F,T(str(i+1),150,WHT if big_ or on else (130,132,146),sh=0),x,470,1.18 if big_ else 1)
        blit(F,T('NFL DRAFT ROUND',62,WHT,False,sh=.6),1000,270)
    return f
def race40(t0,dur,a,b,ca,cb):   # two lanes, bars timed by their real forty times (a slower than b)
    def f(F,t):
        u=t-t0
        if u<0: return
        x0,x1=250,1470; q=u/dur
        for i,((nm_,sec_,lb),c) in enumerate(((a,ca),(b,cb))):
            y=330+i*330; k=clamp(q*b[1]/sec_); rect(F,150,y-105,1880,y+105,(16,18,26),.86); [line(F,(x0+j*(x1-x0)/8,y+60),(x0+j*(x1-x0)/8,y+95),(90,94,110),4) for j in range(9)]
            x=x0+(x1-x0)*k; line(F,(x0,y+20),(x,y+20),c,64,8); cv2.circle(F,(int(x),int(y+20)),54,(8,8,12),-1,cv2.LINE_AA); cv2.circle(F,(int(x),int(y+20)),47,bgr(WHT),-1,cv2.LINE_AA); blit(F,T(f'{nm_}  ·  {lb}',46,WHT,False,800,stroke=6),x0-60,y-68,1,0,clamp(u/.2),0)
            if k>=1 or u>dur+.35: blit(F,T(f'{sec_:.2f}',110,WHT,glow=c),1712,y+16,back((u-(dur if i else dur+.35))/.2) if u>(dur if i else dur+.35) else 0)
        for j in range(16): rect(F,x1+(j%2)*18,225+j*34,x1+18+(j%2)*18,259+j*34,WHT); rect(F,x1+18-(j%2)*18,225+j*34,x1+36-(j%2)*18,259+j*34,(12,12,14))
    return f
def space(t0,t1,t2,t3,col):   # the defense backs up for number 10, and everyone else gets open
    def dot(F,x,y,c,r=36,s='',fc=(10,10,14)): cv2.circle(F,(int(x),int(y)),r+6,(0,0,0),-1,cv2.LINE_AA); cv2.circle(F,(int(x),int(y)),r,bgr(c),-1,cv2.LINE_AA); s and blit(F,T(s,int(r*.95),fc,False,sh=0),x,y+1)
    def f(F,t):
        rect(F,0,0,W,H,(12,62,31))
        for i in range(0,20): x=150+i*110; line(F,(x,0),(x,H),(120,165,130) if i%2==0 else (52,104,68),5 if i%2==0 else 3)
        rect(F,0,0,W,70,(6,30,16),.7); rect(F,0,900,W,H,(6,30,16),.8); a,b,c=[eio((t-q)/.7) for q in (t1,t2,t3)]; run=clamp((t-t0)/(t3+1.2-t0)); dot(F,480,480,(235,235,240),32,'15')
        X=640+330*run; g=(230,60,50); S=((1010+520*a,250+30*a),(1010+470*a,560-120*a),(860+430*b,190+60*b)); 
        for x,y in S: dot(F,x,y,g,34)
        for i,(x,y) in enumerate(((640+200*run,740),(640+330*run,440))):
            if c>0: cv2.circle(F,(int(x),int(y)),int(112*c),(120,230,110),10,cv2.LINE_AA)
            dot(F,x,y,(235,235,240),36)
            if c>.8: blit(F,T('OPEN',56,(120,240,120),False,stroke=8),x+190,y,back((t-t3-.55-.12*i)/.2))
        if a>.5: blit(F,T('BACKING UP',50,(255,150,140),False,stroke=8),1500,215,1,0,clamp((a-.5)*3))
        dot(F,X,230,col,46,'10'); line(F,(X+62,230),(X+130+60*run,230),col,12,7)
        for x,y in S[:2]:
            if a>0 and a<1: line(F,(x-60,y),(x-60-150*(1-a)-40,y),(255,140,130),8)
    return f
def kickret(t0,t1,t2,col):   # 105 yards, then a flag lands on it
    def f(F,t):
        u=t-t0
        if u<0: return
        x0,x1=290,1710; y=520; grass(F,x0,x1,y,330,10,250,(1-ease(u/.3))*300); K=(x1-x0)/100.
        for x,w_ in ((x0-60,x0),(x1,x1+60)): rect(F,x,y-165,w_,y+165,(150,24,36))
        k=clamp((t-t0-.25)/(t1-t0-.25)); q=np.linspace(0,k,120); X=x0-5*K+105*K*q; Y=y+70*np.sin(q*7.5)*(1-q*.4); P=[np.int32(np.stack([X,Y],1)*16)]; cv2.polylines(F,P,False,(0,0,0),30,cv2.LINE_AA,4); cv2.polylines(F,P,False,bgr(col),18,cv2.LINE_AA,4); cv2.circle(F,(int(X[-1]),int(Y[-1])),42,(8,8,12),-1,cv2.LINE_AA); cv2.circle(F,(int(X[-1]),int(Y[-1])),36,bgr(WHT),-1,cv2.LINE_AA); blit(F,T('10',34,(14,14,18),False,sh=0),X[-1],Y[-1]+1)
        blit(F,T(f'{int(round(105*k))}',210,WHT,glow=(255,60,40)),850,200); blit(F,T('YARDS',110,WHT,stroke=8),1230,215)
        if t>t2: blit(F,flagspr(460),1000,500-900*(1-ease((t-t2)/.35)),1+.06*math.sin((t-t2)*9)*math.exp(-(t-t2)*3),-12+240*(1-ease((t-t2)/.4)))
    return f
def flagspr(s):
    def mk():
        im=Image.new('RGBA',(1000,820),(0,0,0,0)); d=ImageDraw.Draw(im); P=[(90,170),(300,90),(520,190),(760,80),(930,240),(860,470),(910,680),(640,620),(430,740),(220,640),(70,700),(150,430)]; d.polygon(P,fill=(255,205,0,255),outline=(120,86,0,255)); d.line(P+[P[0]],fill=(120,86,0,255),width=14,joint='curve')
        for a,b in (((300,90),(380,420)),((760,80),(640,400)),((910,680),(700,470)),((220,640),(330,470))): d.line((a,b),fill=(214,160,0,255),width=20)
        return pm(im.resize((s,int(s*.82)),Image.LANCZOS))
    return memo(('flag',s),mk)
def wholefield(t0,col):
    def f(F,t):
        u=t-t0
        if u<0: return
        x0,x1,y=230,1770,500; grass(F,x0,x1,y,420,10,250); k=eio(u/1.1); rect(F,x0,y-210,x0+(x1-x0)*k,y+210,col,.42); x=x0+(x1-x0)*k
        for j in range(9): yy=y-180+45*j; line(F,(max(x0,x-160-70*((j*5)%4)),yy),(x,yy),WHT if j%2 else col,9)
    return f
def onecard(t0,col):   # ball stopped one yard short
    def f(F,t):
        u=t-t0
        if u<0: return
        rect(F,0,0,W,H,(12,66,32)); rect(F,1330,0,W,H,(60,24,110)); line(F,(1330,0),(1330,H),WHT,26); [line(F,(1330-150*i,0),(1330-150*i,H),(110,160,122),5) for i in range(1,9)]; blit(F,T('END ZONE',150,(120,80,190),False,sh=0),1640,540,1,90); e=ease(u/.55); x=300+875*e
        for j in range(6): line(F,(x-150-60*j,480+24*j),(x-90-40*j,480+24*j),(190,225,200),7)
        cv2.ellipse(F,((float(x),540.),(230,140),0.),(30,66,140),-1,cv2.LINE_AA); cv2.ellipse(F,((float(x),540.),(230,140),0.),(255,255,255),6,cv2.LINE_AA); [line(F,(x-34+17*i,516),(x-34+17*i,564),WHT,6) for i in range(5)]; line(F,(x-46,540),(x+46,540),WHT,6)
        if u>.6: line(F,(1240,700),(1240,800),WHT,7); line(F,(1330,700),(1330,800),WHT,7); line(F,(1240,750),(1330,750),(255,222,0),12); blit(F,T('1 YARD',150,WHT,stroke=12),900,760,back((u-.6)/.2))
    return f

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
def likesub(t0,tl,ts,cx=1000,cy=800,gap=30,k=1.,both=True):   # the two buttons slide in, each is pressed on its spoken word
    def f(F,t):
        if t<t0: return
        a,b=likebtn('like',False).shape[1]*k,likebtn('sub',False).shape[1]*k; W_=a+gap+b if both else a; x=cx-W_/2
        for i,(kind,tp,w_) in enumerate((('like',tl,a),('sub',ts,b))[:2 if both else 1]):
            e=ease((t-t0-.07*i)/.32); u=t-tp; z=1. if u<-.09 else 1-.14*clamp((u+.09)/.09) if u<0 else 1+.13*math.exp(-u*7)*math.cos(u*16)
            X=x+w_/2; Y=cy+260*(1-e); x+=w_+gap
            if 0<=u<.45: r=u/.45; cv2.ellipse(F,((float(X),float(Y)),(float(w_*(.9+.35*r)),float(138*k*(1.0+1.1*r))),0.),bgr((60,150,255) if kind=='like' else (255,70,60)),max(1,int(12*(1-r))),cv2.LINE_AA)
            blit(F,likebtn(kind,u>=0),X,Y,z*k,0,clamp((t-t0-.07*i)/.12))
    return f
