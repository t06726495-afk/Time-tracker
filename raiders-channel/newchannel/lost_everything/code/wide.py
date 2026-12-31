# wide.py plain|sharp i n: the square Dyer clips cut to a full-width 16:9 picture (1920x1080). sharp = cleaned with Real-ESRGAN first
import cv2,sys,os,glob,numpy as np
WIN=dict(aub=(.39,7,103),aubrep=(.62,11,56),aubrun=(.42,9,134),aubkick=(.335,36,144),aubwin=(.44,4,57))   # middle of the window (part of the height), first and last frame used
mode,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); J=[(c,f,y) for c,(y,a,b) in WIN.items() for f in range(a,b+1)]; J=[j for j in J if j[0]!='aubkick']+[j for j in J if j[0]=='aubkick']; J=J[i::n]
if mode=='sharp':
    import onnxruntime as ort; cv2.setNumThreads(1); o=ort.SessionOptions(); o.intra_op_num_threads=1; s=ort.InferenceSession('sr.onnx',o); nm=s.get_inputs()[0].name
for c,f,y in J:
    y=y if c!='aubkick' else float(np.interp(f,[96,140],[.335,.41])); p=f'clip/{c}/{f:04d}.jpg'; q=f'clip/{c}2/{f:04d}.jpg'; ok=f'clip/{c}2/{f:04d}.ok'; os.makedirs(f'clip/{c}2',exist_ok=True)
    if not os.path.exists(p) or os.path.exists(ok): continue
    a=cv2.imread(p); h,w=a.shape[:2]; vh=round(w*9/16); t=int(min(h-vh,max(0,h*y-vh/2))); a=a[t:t+vh]; g=cv2.resize(a,(1920,1080),interpolation=cv2.INTER_CUBIC)
    if mode=='sharp':
        x=cv2.resize(a,(640,360),interpolation=cv2.INTER_AREA); r=s.run(None,{nm:(x[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1].clip(0,1)*255
        g=(cv2.resize(r.astype(np.float32),(1920,1080),interpolation=cv2.INTER_AREA)*.65+g*.35).clip(0,255).astype(np.uint8)
    cv2.imwrite(q[:-4]+'.tmp.jpg',g,[1,94]); os.replace(q[:-4]+'.tmp.jpg',q)
    if mode=='sharp': open(ok,'w').close()
print('done',mode,i)
