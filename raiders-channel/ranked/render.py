import sys, subprocess, time
from plan import *
mode=sys.argv[1]
if mode=='fake':
    WT={}; SP2={}; T=.1
    for k in ORDER:
        w=LN[k].split(); WT[k]=[(norm(x),T+i*.33) for i,x in enumerate(w)]; SP2[k]=(T,T+len(w)*.33); T+=len(w)*.33+.3
    A=None
else: A,WT,SP2=build()
END=max(b for a,b in SP2.values())+1.1; SC=scenes(WT,SP2,END)
if mode in('fake','stills'):
    a,b=int(sys.argv[2]),int(sys.argv[3]); ims=[]
    for i in range(a,min(b,len(SC))):
        t=(SC[i+1][0] if i+1<len(SC) else END)-.03; f=cv2.resize(frame(SC,t),(640,360),interpolation=cv2.INTER_AREA); f=f.copy(); cv2.putText(f,str(i),(4,350),0,.6,(0,120,255),2); ims.append(f)
    while len(ims)%4: ims.append(np.zeros((360,640,3),np.uint8))
    cv2.imwrite(sys.argv[4],np.vstack([np.hstack(ims[r:r+4]) for r in range(0,len(ims),4)])[...,::-1]); print(len(SC),round(END,1))
elif mode=='info':
    wf.write(D+'voice.wav',24000,np.clip(A,-1,1).astype(np.float32)); json.dump(dict(end=END,cuts=[s[0] for s in SC],titles=[at for at in [SP2[k][0] for k in ORDER if k[1]=='1' and k[0] in 'ABCDEFGH']],wt=WT),open(D+'info.json','w'))
    d=np.diff([s[0] for s in SC]+[END]); print('len',round(END,2),'scenes',len(SC),'min/mean/max shot',d.min().round(2),d.mean().round(2),d.max().round(2)); print([(i,round(x,2)) for i,x in enumerate(d) if x<.7 or x>4.5]); assert (d>0).all()
else:
    p,n=int(sys.argv[2]),int(sys.argv[3]); N=int(END*FPS); a,b=N*p//n,N*(p+1)//n; cv2.setNumThreads(1); t0=time.time()
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-threads','1','-pix_fmt','yuv420p','-g','60',f'{D}part{p}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): ff.stdin.write(frame(SC,i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); print(p,b-a,round(time.time()-t0,1),'s')
