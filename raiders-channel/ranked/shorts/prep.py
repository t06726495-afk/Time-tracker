# prep.py i n: upscale (Real-ESRGAN general x4v3, BSD-3), cut the subject out (IS-Net, Apache-2.0), fill the background behind it
import sys,time,numpy as np,cv2,onnxruntime as ort,os
from photos import *
i,n=int(sys.argv[1]),int(sys.argv[2]); only=sys.argv[3].split(',') if len(sys.argv)>3 else None
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.enable_cpu_mem_arena=False; sr=ort.InferenceSession('../v2/sr.onnx',o); sn=sr.get_inputs()[0].name; seg=ort.InferenceSession('../cut/isnet.onnx',o); gn=seg.get_inputs()[0].name
TW=1254
for k in (only or list(P)[i::n]):
    if os.path.exists(f'pp/{k}.jpg') and not only: continue
    t=time.time(); p,b=path(k); a=cv2.imread(p); a=a if b is None else a[b[1]:b[3],b[0]:b[2]]; h,w=a.shape[:2]; th=round(TW*h/w)
    s=min(1,620/w); x=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s<1 else a
    y=sr.run(None,{sn:(x[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1].clip(0,1)*255
    y=cv2.resize(y.astype(np.float32),(TW,th),interpolation=cv2.INTER_AREA); l=cv2.resize(a,(TW,th),interpolation=cv2.INTER_CUBIC).astype(np.float32); im=(y*.78+l*.22).clip(0,255).astype(np.uint8)
    q=cv2.resize(a[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5; m=seg.run([seg.get_outputs()[0].name],{gn:q.transpose(2,0,1)[None]})[0].squeeze(); m=(m-m.min())/(m.max()-m.min()+1e-6); m=cv2.resize(m,(TW,th),interpolation=cv2.INTER_CUBIC).clip(0,1); m=np.clip((m-.15)/.7,0,1)
    sm=cv2.resize(im,(TW//4,th//4),interpolation=cv2.INTER_AREA); d=cv2.dilate((cv2.resize(m,(TW//4,th//4))>.1).astype(np.uint8),np.ones((9,9),np.uint8)); f=cv2.inpaint(sm,d,5,cv2.INPAINT_TELEA); f=cv2.resize(cv2.GaussianBlur(f,(0,0),3),(TW,th),interpolation=cv2.INTER_CUBIC); dm=cv2.GaussianBlur(cv2.resize(d.astype(np.float32),(TW,th)),(0,0),6)[...,None]; bg=(im*(1-dm)+f*dm).clip(0,255).astype(np.uint8)
    cv2.imwrite(f'pp/{k}.jpg',im,[1,94]); cv2.imwrite(f'pp/{k}_bg.jpg',bg,[1,92]); cv2.imwrite(f'pp/{k}_m.png',(m*255).astype(np.uint8)); print(k,w,h,'%.1fs'%(time.time()-t),'mask %.2f'%m.mean(),flush=True)
