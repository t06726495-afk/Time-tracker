# shp.py out i:frac i:frac ... : chosen shots on one sheet
import sys; from render import *
R=[]
for x in sys.argv[2:]:
    i,fr=x.split(':'); i=int(i); q=cv2.resize(frame(SH[i]['t']+SH[i]['d']*float(fr)),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(q,x,(400,262),0,.45,(0,0,0),3); cv2.putText(q,x,(400,262),0,.45,(0,255,255),1); R.append(q)
while len(R)%4: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[j:j+4]) for j in range(0,len(R),4)]),[1,86])
