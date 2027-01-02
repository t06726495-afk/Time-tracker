# slow.py video : finds stretches where the picture hardly changes, and how often it cuts
import sys,subprocess,numpy as np
f=sys.argv[1]; W,H=96,54
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','2','-i',f,'-vf',f'fps=4,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3).astype(np.float32)
d=np.abs(np.diff(x,axis=0)).mean((1,2,3)); cut=np.r_[0,np.where(d>22)[0]+1,len(x)]
L=np.diff(cut)/4; m=lambda s:f'{int(s//60)}:{int(s%60):02d}'
# a hold: every picture in the stretch stays close to its first picture
o=[];i=0
while i<len(x):
    j=i+1
    while j<len(x) and np.abs(x[j]-x[i]).mean()<13: j+=1
    if (j-i)/4>=6.5: o.append((m(i/4),round((j-i)/4,1)))
    i=j
print(f,'cuts/min',round(len(L)/(len(x)/240),1),'median shot',np.median(L),'holds>=6.5s:',len(o),'total',sum(b for _,b in o)); print('  ',o)
