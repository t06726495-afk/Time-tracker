# sheet of a finished edit, 3 frames of every shot (start, middle, end). usage: strip.py in.mp4 out.png 0,51,101,...   (the cut frames)
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]); cut=[int(x) for x in sys.argv[3].split(',')]; F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(cv2.resize(f,(270,360),interpolation=cv2.INTER_AREA))
print(len(F),'frames'); col=[]
for a,b in zip(cut,cut[1:]): col.append(np.vstack([F[min(i,len(F)-1)] for i in (a+4,(a+b)//2,b-4)]))
cv2.imwrite(sys.argv[2],np.hstack(col))
