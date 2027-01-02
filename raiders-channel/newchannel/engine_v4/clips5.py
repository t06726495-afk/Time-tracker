# clips5.py: cuts the source videos into frame folders (sharpened a little). name -> (file, start, end, crop box)
import cv2,os,sys,json,concurrent.futures as cf
cv2.setNumThreads(1); X=os.path.dirname(os.path.abspath(__file__))+'/../x/'; A='1745091231531585555'; CT='1436366284837556224'; ST='950429545664000001'; PD='1887518650497745178'; DU='1889826581037588886'; HS='1890785641526374441'; GA='../../two/x/1934742168943644854'
C=dict(ra=(A,55.9,71,(0,0,720,578)),rk=(A,121.5,134.5,(0,0,720,578)),rtd=(A,82.,88.6,(0,0,720,578)),ct=(CT,0,9.,(0,0,720,664)),ct2=(CT,21.2,29.95,(0,70,720,656)),sp=(ST,2.,13.9,(8,0,532,352)),cj=(ST,20.6,31.,(8,0,532,352)),pod=(PD,0,3.4,(0,0,720,420)),pod2=(PD,41.5,46.7,(0,0,720,420)),
 gat=(GA,57.,66.2,(0,200,480,852)),dup=(DU,0.,9.9,(0,90,1760,1080)),dupn=(DU,10.1,12.,(0,0,1920,1080)),dupn2=(DU,39.6,44.,(0,0,1920,1080)),mis=(DU,57.8,68.9,(0,100,1742,1080)),hl=(HS,2.5,16.,(4,440,572,790)),hl2=(HS,17.,22.5,(4,440,572,790)),hl3=(HS,29.5,37.5,(4,440,572,790)),hl4=(HS,48.,56.5,(4,440,572,790)),hl5=(HS,68.8,73.5,(4,440,572,790)),osint=('../../two/x/1880342969095442901',69.55,73.12,(262,0,1642,1080)),osrip=('../../two/x/1880342969095442901',73.14,74.95,(262,0,1642,1080)),ostd=('../../two/x/1880342969095442901',125.72,131.7,(262,0,1642,1080)),oswin=('../../two/x/1880342969095442901',146.0,148.9,(262,0,1642,1080)))
def cut(n):
    f,a,b,(x0,y0,x1,y1)=C[n]; os.makedirs(f'clip/{n}',exist_ok=True); v=cv2.VideoCapture(X+f+'.mp4'); fps=v.get(5); v.set(0,a*1000); k=0; s=min(2.,1080/(y1-y0)) if y1-y0<1000 else 1.; q=max(1,round(fps/30))
    for i in range(int((b-a)*fps)):
        ok,im=v.read()
        if not ok: break
        if i%q: continue
        im=im[y0:y1,x0:x1]; im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC) if s!=1 else im; g=cv2.GaussianBlur(im,(0,0),2.0 if s>1.5 else 1.3); im=cv2.addWeighted(im,1.45,g,-.45,0); cv2.imwrite(f'clip/{n}/{k:04d}.jpg',im,[1,92]); k+=1
    return n,round(fps/q,4),k,im.shape
with cf.ProcessPoolExecutor(4) as e: R=list(e.map(cut,sys.argv[1:] or C))
j=json.load(open('clip/fps_new.json')) if os.path.exists('clip/fps_new.json') else {}; j.update({r[0]:r[1] for r in R}); json.dump(j,open('clip/fps_new.json','w')); print(*R,sep='\n')
