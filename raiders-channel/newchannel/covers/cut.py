# cut.py name src box tw [fx0 fy0 fx1 fy1]: fresh person cutout of one crop, straight from the original photo
import sys,cv2,numpy as np,onnxruntime as ort
from T import *
J={ 'pr':('lost','prrun',(160,0,900,660),1700),
    'pe':('lost','pepost',(0,0,1000,720),1700),
    'cd':('lost','clduo',(640,10,1192,640),1200),
    'cc':('lost','clcut',(330,0,1010,470),1700),
    'cr':('lost','clrun',(0,0,850,590),1700),
    'la':('lost','lart',(0,0,660,720),1400),
    'lh':('lost','ladraft',(250,0,1000,522),1700),
    'rf':('two','refhead',(300,100,980,720),1900),
    'yg':('two','youngwalk',(380,0,900,720),1300) }
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.enable_cpu_mem_arena=False; seg=ort.InferenceSession(R+'two/ed/isnet.onnx',o); gn=seg.get_inputs()[0].name; on=seg.get_outputs()[0].name
def mask(a):
    q=cv2.resize(a[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5; m=seg.run([on],{gn:q.transpose(2,0,1)[None]})[0].squeeze(); m=(m-m.min())/(m.max()-m.min()+1e-6); return m
for n in sys.argv[1:]:
    d,k,b,tw=J[n]; full,_=raw(d,k,2560,.35); s=2560/{'prrun':1260,'pepost':1280,'clduo':1192,'clcut':1280,'clrun':850,'lart':660,'ladraft':1220,'refhead':1280,'youngwalk':1280}[k]; c=full[int(b[1]*s):int(b[3]*s),int(b[0]*s):int(b[2]*s)]; h=round(tw*c.shape[0]/c.shape[1]); c=cv2.resize(c,(tw,h),interpolation=cv2.INTER_AREA if c.shape[1]>tw else cv2.INTER_CUBIC)
    m=mask(c.clip(0,255).astype(np.uint8)); m2=mask(c[:,::-1].clip(0,255).astype(np.uint8))[:,::-1]; m=cv2.resize((m+m2)/2,(tw,h),interpolation=cv2.INTER_CUBIC).clip(0,1); m=np.clip((m-.22)/.6,0,1)
    np.savez_compressed(f'cut_{n}.npz',c.clip(0,255).astype(np.uint8),(m*255).astype(np.uint8)); print(n,c.shape)
