# clips.py: cut the source videos into frame folders at the size they are shown (sharpened a little). name -> (file, start, end, crop box)
import cv2,os,sys,numpy as np,concurrent.futures as cf
X=os.path.dirname(os.path.abspath(__file__))+'/../x/'
C=dict(aub=('1745091231531585555',55.0,58.45,(0,0,720,664)),aubrep=('1745091231531585555',66.9,69.6,(0,0,720,664)),aubrun=('1745091231531585555',60.0,65.3,(0,0,720,664)),aubkick=('1745091231531585555',122.9,127.75,(0,0,720,664)),aubwin=('1745091231531585555',130.4,133.6,(0,0,720,664)),
 catch=('1436366284837556224',0.0,9.0,(0,60,720,664)),strip=('950429545664000001',2.0,13.9,(8,0,532,360)),osucrowd=('1266072318729691136',10.0,11.0,(0,390,720,720)),
 bell=('2096293246964023766',0.0,8.3,(0,60,812,900)),cl24=('1837865196204785717',35.6,37.3,(0,180,720,1000)),clwalk=('1837865196204785717',1.0,4.6,(0,240,720,1000)),clfield=('1837865196204785717',48.4,50.1,(0,300,720,1100)),
 hs1=('1890785641526374441',3.6,9.0,(4,440,572,790)),hs2=('1890785641526374441',9.9,16.0,(4,440,572,790)),hs3=('1890785641526374441',50.4,55.4,(4,440,572,790)),paper=('1889826581037588886',8.0,11.4,(300,60,1640,1010)),paper2=('1889826581037588886',40.2,43.4,(300,60,1640,1010)),sign=('1889826581037588886',2.4,7.6,(0,0,1700,1080)))
HT=1080
def cut(n):
    f,a,b,(x0,y0,x1,y1)=C[n]; os.makedirs(f'clip/{n}',exist_ok=True); v=cv2.VideoCapture(X+f+'.mp4'); fps=v.get(5); v.set(1,int(a*fps)); k=0; s=HT/(y1-y0) if n not in('paper','paper2','sign') else 1.; q=max(1,round(fps/30))
    for i in range(int((b-a)*fps)):
        ok,im=v.read()
        if not ok: break
        if i%q: continue
        im=im[y0:y1,x0:x1]; im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC) if s!=1 else im
        g=cv2.GaussianBlur(im,(0,0),2.2 if s>1.8 else 1.4); im=cv2.addWeighted(im,1.55,g,-.55,0); cv2.imwrite(f'clip/{n}/{k:04d}.jpg',im,[1,93]); k+=1
    return n,k,round(fps/q,2),im.shape
if __name__=='__main__':
    with cf.ThreadPoolExecutor(3) as e: print(*e.map(cut,sys.argv[1:] or C),sep='\n')
