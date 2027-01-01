# covers.py oA|oB|nA|nB : thumbnails, drawn at 1920x1080 and saved at 1280x720
import os,sys; os.environ['VID']=sys.argv[1][0]
from ph import *
import photos as P
try: from Gn2 import *
except Exception as e: print('Gn2',e)
O='../covers/'
def out(F,n): a=cv2.resize(F,(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(O+n+'.jpg',a,[1,94]); cv2.imwrite(O+n+'_small.jpg',cv2.resize(a,(246,138),interpolation=cv2.INTER_AREA),[1,92])
def big(F,t,s,x,y,col,ax=0,rot=0,stroke=18,sc=(8,8,12),mw=None):
    if mw: s=fit(t,s,mw)
    S=T(t,s,col,'An',0,stroke,sc,sh=.9); P_=int(s*.22)+18; blit(F,S,x-(P_ if ax==0 else 0),y,1,rot,1,ax,.5); return s
def rays(F,c,cx,cy,n=16,a=.22,k=0.):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); th=np.arctan2(yy-cy,xx-cx); r=np.hypot(xx-cx,yy-cy); m=(np.sin(th*n+k)>0).astype(np.float32)*np.exp(-(r/1300)**2)*a; m=cv2.GaussianBlur(m,(0,0),3); F[:]=np.clip(F+m[...,None]*np.array(bgr(c),np.float32),0,255).astype(np.uint8)
def glow(F,c,cx,cy,rx,ry,a): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))[...,None]*a; F[:]=np.clip(F+g*np.array(bgr(c),np.float32),0,255).astype(np.uint8)
def vig(F,a=.5): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-a*np.clip(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.62))**2,0,1); F[:]=(F*v[...,None]).astype(np.uint8)
w=sys.argv[1]; F=np.zeros((H,W,3),np.uint8)
if w=='oA':   # a page of the rulebook with the line crossed out
    pg=paper(W+200,H+200,7,(240,232,212)); F[:]=pg[60:60+H,60:60+W]; im=Image.fromarray(F[...,::-1].copy()); d=ImageDraw.Draw(im); r=np.random.default_rng(5)
    for i in range(15):
        y=60+i*74; x=90
        while x<1180: L=int(r.integers(60,230)); d.rounded_rectangle((x,y,min(1200,x+L),y+22),6,fill=(206,197,176)); x+=L+22
    d.line((58,0,58,H),fill=(214,120,110),width=6); F[:]=np.asarray(im)[...,::-1]; glow(F,(255,214,90),1480,520,620,640,.55)
    S=sticker('pkblue',1160,bd=13); blit(F,S,1520,610,1,0)
    big(F,'THEY HAD TO',190,70,170,(20,20,26),stroke=14,sc=(250,246,236)); big(F,'CHANGE',390,62,455,(214,32,30),stroke=18,sc=(250,246,236)); big(F,'THE RULES',300,66,800,(20,20,26),stroke=16,sc=(250,246,236)); out(F,'outsmarted_A')
if w=='oB':   # banned in five days
    Ph('pkrun',z=(1.0,1.0),dark=.5,gray=.5)(F,0,0,1) if 0 else None; F[:]=(26,16,14); rays(F,(70,110,255),1420,520,18,.30); glow(F,(60,110,255),1420,560,620,640,.55); S=cutspr('pkblue',1180,(255,214,70),fb=.0); blit(F,S,1478,612,1,0); vig(F,.45)
    big(F,'LEGAL',300,60,190,(96,226,120)); big(F,'SATURDAY',170,64,400,WHT); big(F,'BANNED',370,56,660,(250,52,46)); big(F,'THURSDAY',170,64,900,WHT); out(F,'outsmarted_B')
if w=='nA':   # the trap closing on a draft night photo
    F[:]=(12,10,18); glow(F,(255,64,36),1290,540,760,560,.72); rays(F,(255,130,70),1290,540,20,.20); S=cutspr('youngdraft',800,(255,196,100),fb=.0,box_=(0,0,1,1)); blit(F,S,1290,596,1,0); y=np.clip((np.arange(H)-935)/60,0,1); F[:]=(F*(1-.97*y[:,None,None])).astype(np.uint8); off=.655*696; blit(F,jawspr(True),-20,540+118-666-off,1,0,1,0,0); blit(F,jawspr(False),-20,540-118-40+off+78,1,0,1,0,0)
    big(F,"IT'S A",290,66,352,WHT,0,0,22); big(F,'TRAP',480,58,712,(255,214,60),0,0,28); out(F,'onepick_A')
if w=='nB':   # one of twenty-eight
    wl=Wall() if 0 else None; CWx,CHx=270,262; yrs=[a[0] for a in P.W28]; gx=(W-7*CWx)/2+CWx/2+5
    o=[y for y in yrs if y!=2013]; o.insert(10,2013); yrs=o
    for i,y in enumerate(yrs):
        a=cv2.imread(f'pp/f{y}.jpg'); h_,w_=a.shape[:2]; k=max((CWx-10)/w_,(CHx-10)/h_); b=cv2.resize(a,(int(w_*k)+1,int(h_*k)+1),interpolation=cv2.INTER_AREA); x0=(b.shape[1]-(CWx-10))//2; b=b[int(.03*h_*k):,x0:x0+CWx-10][:CHx-10]
        if b.shape[0]<CHx-10: b=cv2.copyMakeBorder(b,0,CHx-10-b.shape[0],0,0,cv2.BORDER_REPLICATE)
        X,Y=int(gx+(i%7)*CWx-CWx/2),int(8+(i//7)*(CHx+6)); g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); b=(cv2.merge((g,g,g))*.62+b*.10).astype(np.uint8)
        F[Y:Y+CHx-10,X:X+CWx-10]=b
        if y==2013: qx,qy=X+CWx/2-5,Y+CHx/2-5
        else: cv2.line(F,(X+34,Y+34),(X+CWx-44,Y+CHx-44),(28,30,214),15,cv2.LINE_AA); cv2.line(F,(X+CWx-44,Y+34),(X+34,Y+CHx-44),(28,30,214),15,cv2.LINE_AA)
    y=np.clip((np.arange(H)-520)/300,0,1); F[:]=(F*(1-.88*y[:,None,None])).astype(np.uint8); qy-=70; glow(F,(255,200,80),qx,qy,420,420,.75); a_,b_=int(qx-235),int(qy-235)
    cv2.rectangle(F,(a_+8,b_+14),(a_+478,b_+484),(6,6,8),-1); cv2.rectangle(F,(a_,b_),(a_+470,b_+470),(30,150,236),-1); cv2.rectangle(F,(a_,b_),(a_+470,b_+470),(170,240,255),12); blit(F,T('?',430,(44,26,6),'An',0,0,sh=0),qx,qy+8)
    big(F,'1 OF 28',470,960,815,(255,214,60),.5,0,28); out(F,'onepick_B')
