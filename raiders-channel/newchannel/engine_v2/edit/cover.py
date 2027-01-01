# cover.py: thumbnails, 1280x720
from G import *
def out(F,n): cv2.imwrite(n,cv2.resize(F,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
def base(k):
    F=np.zeros((H,W,3),np.uint8); B=stagebg()[:,40:40+W]; F[:]=cv2.convertScaleAbs(B,alpha=1.5); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-(((xx-W*.5)/(W*.45))**2+((yy-H*.45)/(H*.55))**2)); F[:]=np.clip(F+np.array(bgr(ACC[k]),np.float32)*g[...,None]*.34,0,255).astype(np.uint8); return F
def big(F,t,s,x,y,col,ax=0,rot=0,stroke=16): S=T(t,s,col,'An',0,stroke,(8,8,12)); blit(F,S,x-(pads(s) if ax==0 else 0),y,1,rot,1,ax,.5)
# A: three stars, one number
F=base(3); blit(F,cutspr('larun',900,ACC[4]),330,1100,1,0,1,.5,1); blit(F,cutspr('prcut',900,ACC[6]),1620,1110,1,0,1,.5,1); blit(F,cutspr('clrun',1180,ACC[3],box_=(.16,0,1,.86),solid=1),1000,1200,1,0,1,.5,1)
y=np.clip((np.arange(H)-560)/420,0,1); F[:]=(F*(1-.88*y[:,None,None])).astype(np.uint8); big(F,'LOST EVERYTHING',270,960,890,WHT,.5); q=T('0 NFL GAMES',150,(255,214,60),'An',0,16,(8,8,12)); blit(F,q,960,668,1,-3); out(F,'coverA.jpg')
# B: one face, split: the star and the cell
F=base(3); a=dict(box_=(.16,0,1,.86),solid=1); CX,CY=1590,1230; G_=F.copy(); blit(F,cutspr('clrun',1230,ACC[3],**a),CX,CY,1,0,1,.5,1); blit(G_,cutspr('clrun',1230,None,gray=1.,**a),CX,CY,1,0,1,.5,1); g=cv2.cvtColor(G_,cv2.COLOR_BGR2GRAY); G_=cv2.convertScaleAbs(cv2.merge((g,g,g)),alpha=.80)
bar=np.dstack([np.repeat((np.clip(1-np.abs(np.arange(46)-16)/30,0.12,1)[None,:]*np.array(c)),H,0) for c in (126,122,118)]+[np.full((H,46),255.)]).astype(np.uint8); SP=1290
for i in range(5): blit(G_,bar,SP+95+140*i,H/2)
F[:,SP:]=G_[:,SP:]; cv2.line(F,(SP,0),(SP,H),(245,245,245),12); y=np.clip((900-np.arange(W))/900,0,1); F[:]=(F*(1-.55*y[None,:,None])).astype(np.uint8)
big(F,'LOST',400,50,300,WHT); big(F,'EVERYTHING',236,50,610,(250,60,56)); blit(F,T('0 NFL GAMES',170,(255,214,60),'An',0,16,(8,8,12)),50-pads(170),860,1,0,1,0,.5); out(F,'coverB.jpg')
