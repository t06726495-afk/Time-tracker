# is there enough clean footage round each shot before you make it longer? usage: win.py shots.json out.png 0,76,139,...   (cut frames; yellow box = crop, green time = used)
import sys,json,cv2,numpy as np
T=json.load(open(sys.argv[1]))['shots']; cut=[int(c) for c in sys.argv[3].split(',')]; R=[]
for x,a,b in zip(T,cut,cut[1:]):
    c=cv2.VideoCapture(x['src']); W,H,F,N=c.get(3),c.get(4),c.get(5),c.get(7); sp=x.get('speed',1); L=(b-a)/30*sp; k=np.array(x['kx'],float); row=[]
    for t in np.linspace(x['t']-.9,x['t']+L+.5,13):
        c.set(0,max(0,t)*1000); ok,im=c.read(); h=118; w=210
        if not ok or t<0: row.append(np.zeros((h,w,3),np.uint8)); continue
        z=min(w/W,h/H); im=cv2.resize(im,(int(W*z),int(H*z)),interpolation=cv2.INTER_AREA); cx=np.interp((t-x['t'])/sp,k[:,0],k[:,1])*W; cw=min(W,H*.75); x0=np.clip(cx-cw/2,0,W-cw); inside=x['t']-.01<=t<=x['t']+L
        cv2.rectangle(im,(int(x0*z),0),(int((x0+cw)*z)-1,int(H*z)-1),(0,255,255) if inside else (90,90,90),1); p=np.zeros((h,w,3),np.uint8); p[:im.shape[0],:im.shape[1]]=im
        cv2.putText(p,'%.2f'%t,(2,h-4),0,.42,(0,0,0),3); cv2.putText(p,'%.2f'%t,(2,h-4),0,.42,(0,255,0) if inside else (200,200,200),1); row.append(p)
    r=np.hstack(row); cv2.putText(r,x['top']+' (file ends %.1f)'%(N/F),(4,12),0,.42,(0,0,0),3); cv2.putText(r,x['top']+' (file ends %.1f)'%(N/F),(4,12),0,.42,(255,255,255),1); R.append(r)
cv2.imwrite(sys.argv[2],np.vstack(R))
