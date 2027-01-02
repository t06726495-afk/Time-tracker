# shs.py frac start end out : frames of each shot on one sheet
import sys; from render import *
fr=float(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); R=[]
for i in range(a,min(b,len(SH))):
    q=cv2.resize(frame(SH[i]['t']+max(.02,SH[i]['d']*fr)),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(q,str(i),(440,262),0,.5,(0,0,0),3); cv2.putText(q,str(i),(440,262),0,.5,(0,255,255),1); R.append(q)
while len(R)%4: R.append(R[0]*0)
cv2.imwrite(sys.argv[4],np.vstack([np.hstack(R[j:j+4]) for j in range(0,len(R),4)]),[1,84])
