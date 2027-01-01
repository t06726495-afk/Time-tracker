# track.py NAME T0 T1 X Y [half size]: follow one player through a cut clip (template matching that updates itself). Starts at T0, runs to T1 (may be earlier). Prints K for follow()
import cv2,sys,json,numpy as np
def track(n,t0,t1,x,y,hs=46,sr=46,keep=.86):
    f=json.load(open(f'clip/fps_{n}.json'))[n]; st=max(1,round(f/30)); i0,i1=int(t0*f),int(t1*f); d=st if i1>i0 else -st; rd=lambda i:cv2.imread(f'clip/{n}/{i:04d}.jpg').astype(np.float32); a=rd(i0); cut=lambda im,x,y:cv2.getRectSubPix(im,(2*hs,2*hs),(float(x),float(y))); tp=cut(a,x,y); first=tp.copy(); K=[(i0/f,x,y)]; vx=vy=0; sc=[]
    w=np.exp(-((np.mgrid[0:2*hs,0:2*hs][1]-hs)**2+(np.mgrid[0:2*hs,0:2*hs][0]-hs)**2)/(2*(hs*.55)**2)).astype(np.float32)[...,None]
    for i in range(i0+d,i1+(1 if d>0 else -1),d):
        im=cv2.imread(f'clip/{n}/{i:04d}.jpg')
        if im is None: break
        im=im.astype(np.float32); px,py=x+vx,y+vy; R=hs+sr; win=cv2.getRectSubPix(im,(2*R,2*R),(float(px),float(py))); M=np.repeat(w,3,2); r=cv2.matchTemplate(win,tp,cv2.TM_CCORR_NORMED,mask=M) ; r0=cv2.matchTemplate(win,first,cv2.TM_CCORR_NORMED,mask=M); yy,xx=np.mgrid[0:r.shape[0],0:r.shape[1]]; r=r*.8+r0*.2-.00002*((xx-sr)**2+(yy-sr)**2); _,v,_,p=cv2.minMaxLoc(r); nx,ny=px+p[0]-sr,py+p[1]-sr; vx,vy=.6*vx+.4*(nx-x),.6*vy+.4*(ny-y); x,y=nx,ny; tp=keep*tp+(1-keep)*cut(im,x,y); K.append((i/f,x,y)); sc.append(v)
    K=sorted(K); X=np.array(K); k=np.ones(5)/5; X=np.vstack([X[:1]]*max(0,7-len(X))+[X]) if len(X)<7 else X
    for c in (1,2): X[2:-2,c]=np.convolve(X[:,c],k,'valid')
    return [(round(float(a),3),round(float(b),1),round(float(c),1)) for a,b,c in X[::3]]+([tuple(round(float(v),2) for v in X[-1])] if (len(X)-1)%3 else []),min(sc) if sc else 1
if __name__=='__main__':
    n=sys.argv[1]; K,m=track(n,*[float(v) for v in sys.argv[2:6]],*( [int(sys.argv[6])] if len(sys.argv)>6 else [])); print(n,'min %.3f'%m,K)
