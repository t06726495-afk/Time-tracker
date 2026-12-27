# prep.py i n [names]: upscale (Real-ESRGAN general x4v3, BSD-3) and cut out the players (IS-Net, Apache-2.0)
import sys,time,numpy as np,cv2,onnxruntime as ort,os
from photos import *
i,n=int(sys.argv[1]),int(sys.argv[2]); only=sys.argv[3].split(',') if len(sys.argv)>3 else None
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.enable_cpu_mem_arena=False; sr=ort.InferenceSession('../v2/sr.onnx',o); sn=sr.get_inputs()[0].name; seg=ort.InferenceSession('../cut/isnet.onnx',o); gn=seg.get_inputs()[0].name
for k in (only or list(P)[i::n]):
    if os.path.exists(f'pp/{k}_m.png') and not only: continue
    t=time.time(); p,b=path(k); a=cv2.imread(p)
    if k=='gleap':      # remove the red arrow and circle someone drew on this photo
        h=a.astype(int); m=((h[...,2]>150)&(h[...,1]<70)&(h[...,0]<80)).astype(np.uint8); m[:, :400]=0; m[465:]=0; m=cv2.dilate(m,np.ones((9,9),np.uint8)); a=cv2.inpaint(a,m,6,cv2.INPAINT_TELEA)
    if k=='gwide': a[0:240,650:815]=a[0:240,815:980][:,::-1]      # corner logo
    a=a[b[1]:b[3],b[0]:b[2]]; h,w=a.shape[:2]; TW=2080 if w/h>1.5 else 1400; th=round(TW*h/w)
    s=min(1,760/w); x=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s<1 else a
    y=sr.run(None,{sn:(x[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1].clip(0,1)*255
    y=cv2.resize(y.astype(np.float32),(TW,th),interpolation=cv2.INTER_AREA); l=cv2.resize(a,(TW,th),interpolation=cv2.INTER_CUBIC).astype(np.float32); im=(y*.76+l*.24).clip(0,255).astype(np.uint8)
    q=cv2.resize(a[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5; m=seg.run([seg.get_outputs()[0].name],{gn:q.transpose(2,0,1)[None]})[0].squeeze(); m=(m-m.min())/(m.max()-m.min()+1e-6); m=cv2.resize(m,(TW,th),interpolation=cv2.INTER_CUBIC).clip(0,1); m=np.clip((m-.15)/.7,0,1)
    cv2.imwrite(f'pp/{k}.jpg',im,[1,94]); cv2.imwrite(f'pp/{k}_m.png',(m*255).astype(np.uint8)); print(k,w,h,'%.1fs'%(time.time()-t),'mask %.2f'%m.mean(),flush=True)
