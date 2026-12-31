# close look at chosen seconds: dense.py out.png file:start:end[:n] ...   prints size and real frame rate
import sys,subprocess,cv2,numpy as np
rows=[]
for a in sys.argv[2:]:
    f,s,e,*n=a.split(':'); s,e=float(s),float(e); n=int(n[0]) if n else 8; c=cv2.VideoCapture(f); W,H,F=int(c.get(3)),int(c.get(4)),c.get(5)
    row=[]
    for t in np.linspace(s,e,n):
        c.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,im=c.read()
        if not ok: im=np.zeros((H,W,3),np.uint8)
        h=300; im=cv2.resize(im,(int(W*h/H),h),interpolation=cv2.INTER_AREA)
        for k in range(1,10): cv2.line(im,(im.shape[1]*k//10,0),(im.shape[1]*k//10,6 if k!=5 else 14),(0,255,255),1); cv2.line(im,(0,h*k//10),(6 if k!=5 else 14,h*k//10),(0,255,255),1)
        cv2.putText(im,f'{t:.2f}',(4,292),0,.6,(0,0,0),4); cv2.putText(im,f'{t:.2f}',(4,292),0,.6,(0,255,255),1); row.append(im)
    r=np.hstack(row); cv2.putText(r,f'{f} {W}x{H} {F:.0f}fps',(60,24),0,.6,(0,0,0),4); cv2.putText(r,f'{f} {W}x{H} {F:.0f}fps',(60,24),0,.6,(255,255,255),1); rows.append(r)
w=max(r.shape[1] for r in rows); cv2.imwrite(sys.argv[1],np.vstack([np.pad(r,((0,3),(0,w-r.shape[1]),(0,0))) for r in rows]))
