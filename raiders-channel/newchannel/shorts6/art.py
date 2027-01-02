# art.py: paper pieces for the vertical Shorts (every remade paper carries a RECREATED label)
def pspr(key,w_,h_,draw,tone=(238,232,214),rot=0):   # a sheet of paper with a shadow; draw(d) draws on a 1x PIL canvas
    def mk():
        a=paper(w_,h_,len(key)+3,tone); im=Image.fromarray(a[...,::-1]).convert('RGBA'); draw(ImageDraw.Draw(im)); P=40; o=Image.new('RGBA',(w_+2*P,h_+2*P),(0,0,0,0)); q=Image.new('L',o.size,0); ImageDraw.Draw(q).rectangle((P,P+14,P+w_,P+h_+14),fill=170); o.putalpha(q.filter(ImageFilter.GaussianBlur(16))); o.alpha_composite(im,(P,P)); return pm(o)
    return memo(('ps',key),mk)
def drop(S_,cx,cy,t0,t1=1e9,rot=0,z=(1.,1.05),d=3.,dy=140):
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=ease(u/.28); blit(F,S_,cx,cy+dy*(1-e),z[0]+(z[1]-z[0])*min(1,u/d),rot,clamp(u/.08))
    return f
INKC=(30,27,24)
def scores(d,hot=True):   # a 1941 newspaper score column
    d.text((450,80),'SUNDAY SPORTS',font=font(92,'O6'),fill=INKC,anchor='mm'); d.line((40,142,860,142),fill=INKC,width=4); d.text((450,186),'COLLEGE FOOTBALL SCORES',font=font(50,'O6'),fill=INKC,anchor='mm'); d.line((40,226,860,226),fill=INKC,width=4); r=np.random.default_rng(4)
    for i in range(13):
        y=290+i*62
        if i in (5,6): d.text((60,y),('Plainfield Teachers','Winona')[i-5],font=font(56,'Se'),fill=INKC,anchor='lm'); d.text((840,y),('27','3')[i-5],font=font(56,'Se'),fill=INKC,anchor='rm')
        else: d.rounded_rectangle((60,y-10,60+int(r.integers(260,520)),y+10),5,fill=(168,160,144)); d.rounded_rectangle((790,y-10,840,y+10),5,fill=(168,160,144))
NEWS=lambda:pspr('news',900,1130,scores)
def win_(d): d.rectangle((0,0,300,84),fill=(58,48,42)); d.text((150,44),'SATURDAY',font=font(46,'O6'),fill=(238,232,214),anchor='mm'); d.text((150,222),'WIN',font=font(140,'An'),fill=(28,128,72),anchor='mm')
WIN=lambda:pspr('win',300,350,win_)
def typed(lines,t0s,cps=26,head='PLAINFIELD TEACHERS COLLEGE',tp=None):   # paper with lines typed on, one after another. lines: (text,size,y)
    base=pspr('typ'+lines[0][0],940,860,lambda d:(d.text((470,90),head,font=font(46,'Se'),fill=INKC,anchor='mm'),d.line((60,140,880,140),fill=INKC,width=3)))
    def f(F,t):
        u=t-(t0s[0]-.5 if tp is None else tp); e=ease(u/.3); cy=800+140*(1-e); blit(F,base,540,cy,1,-1.5,clamp(u/.1))
        for (s_,sz,y),t0 in zip(lines,t0s):
            n=int(clamp((t-t0)*cps,0,len(s_)))
            if n>0: blit(F,T(s_[:n],sz,INKC,'Se',0,sh=0),110-pads(sz),cy-430+y,1,0,1,0)
    for t in t0s: ev('type',t,.8)
    return f
def card(k,t,sub,cy,t0,col=INK,w_=860,t1=1e9):   # white trade card that slides in
    def mk():
        im=Image.new('RGBA',(w_+60,190),(0,0,0,0)); q=Image.new('L',im.size,0); ImageDraw.Draw(q).rounded_rectangle((30,34,w_+30,164),14,fill=170); im.putalpha(q.filter(ImageFilter.GaussianBlur(12))); d=ImageDraw.Draw(im); d.rounded_rectangle((30,26,w_+30,156),14,fill=(250,249,245,255)); d.rounded_rectangle((30,26,52,156),8,fill=AC+(255,)); d.text((86,91),t,font=font(70,'Sr'),fill=INK+(255,),anchor='lm'); sub and d.text((w_+4,91),sub,font=font(40,'B7'),fill=(110,108,104,255),anchor='rm'); return pm(im)
    ev('card',t0)
    def f(F,t_):
        u=t_-t0
        if 0<=u and t_<t1: S_=memo(('cd',t,sub,w_),mk); e=back(u/.26,1.6); blit(F,S_,540+900*(1-min(e,1.02)),cy,1,0,clamp(u/.06))
    return f
def wall(t0,out=None,keep=()):   # all 28 first picks; out: {year: time it goes dark}
    Y=list(range(1999,2027)); cw,ch=250,232
    def sp(y,on):
        def mk(): a=cv2.imread(f'{D}pp/f{y}.jpg'); h,w_=a.shape[:2]; a=a[:int(w_*1.0)] if h>w_ else a; a=cv2.resize(a,(cw-14,ch-14),interpolation=cv2.INTER_AREA) if a.shape[0]==a.shape[1] else cv2.resize(a[:min(h,w_),:min(h,w_)],(cw-14,ch-14),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); return a if on else cv2.convertScaleAbs(cv2.merge((g,g,g)),alpha=.26)
        return memo(('wl',y,on),mk)
    def f(F,t,u,d):
        F[:]=(16,13,12); z=1+.03*u
        for i,y in enumerate(Y):
            q=clamp((t-t0-.012*i)/.10)
            if q<=0: continue
            on=not(out and y in out and t>=out[y]); x=40+(i%4)*cw+7; yy=150+(i//4)*ch; a=sp(y,on); F[yy:yy+ch-14,x:x+cw-14]=cv2.convertScaleAbs(a,alpha=q)
    return f
