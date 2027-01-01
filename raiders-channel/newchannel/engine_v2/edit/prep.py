# prep.py i n [names]: upscale (Real-ESRGAN general x4v3, BSD-3) and cut out the people (IS-Net, Apache-2.0)
import sys,time,numpy as np,cv2,onnxruntime as ort,os
from photos import *
i,n=int(sys.argv[1]),int(sys.argv[2]); only=sys.argv[3].split(',') if len(sys.argv)>3 else None
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.enable_cpu_mem_arena=False; sr=ort.InferenceSession('sr.onnx',o); sn=sr.get_inputs()[0].name; seg=ort.InferenceSession('isnet.onnx',o); gn=seg.get_inputs()[0].name; T0=time.time()
for k in (only or list(P)[i::n]):
    if os.path.exists(f'pp/{k}_m.png') and not only: continue
    if time.time()-T0>900: print('more to do'); break
    t=time.time(); p,b=path(k); a=cv2.imread(p); S=a.shape[1]/1280; b=[int(v*S) for v in b]; a=a[b[1]:b[3],b[0]:b[2]]; h,w=a.shape[:2]
    if w>1300: a=cv2.resize(a,None,fx=1280/w,fy=1280/w,interpolation=cv2.INTER_AREA); h,w=a.shape[:2]
    TW=720 if k[0]=='f' and k[1:].isdigit() else 2080 if w/h>1.5 else 1500; th=round(TW*h/w); s=min(1,640/w); x=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s<1 else a
    y=sr.run(None,{sn:(x[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1].clip(0,1)*255
    y=cv2.resize(y.astype(np.float32),(TW,th),interpolation=cv2.INTER_AREA); l=cv2.resize(a,(TW,th),interpolation=cv2.INTER_CUBIC).astype(np.float32); im=(y*.72+l*.28).clip(0,255).astype(np.uint8)
    q=cv2.resize(a[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5; m=seg.run([seg.get_outputs()[0].name],{gn:q.transpose(2,0,1)[None]})[0].squeeze(); m=(m-m.min())/(m.max()-m.min()+1e-6); m=cv2.resize(m,(TW,th),interpolation=cv2.INTER_CUBIC).clip(0,1); m=np.clip((m-.15)/.7,0,1)
    cv2.imwrite(f'pp/{k}.jpg',im,[1,94]); cv2.imwrite(f'pp/{k}_m.png',(m*255).astype(np.uint8))
print('done',i,'%.0fs'%(time.time()-T0))
