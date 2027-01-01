import onnxruntime as ort
from T import *
f=cv2.imread('slide_raw.png').astype(np.float32); f=cv2.sepFilter2D(f,-1,np.array([0,1,0],np.float32),np.array([.22,.56,.22],np.float32)); d=cv2.fastNlMeansDenoisingColored(f.clip(0,255).astype(np.uint8),None,2.5,6,5,15)
o=ort.SessionOptions(); o.intra_op_num_threads=4; o.enable_cpu_mem_arena=False; sr=ort.InferenceSession(R+'two/ed/sr.onnx',o); sn=sr.get_inputs()[0].name
# keep the AI enlarger at a quarter. At 60% it painted scribbles on the jersey and helmet, and the cover looked AI-made up close
MIX=.25; x0,y0,x1,y1=500,170,980,600; c=d[y0:y1,x0:x1]; y=sr.run(None,{sn:(c[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1].clip(0,1)*255
K=3; y=cv2.resize(y.astype(np.float32),(c.shape[1]*K,c.shape[0]*K),interpolation=cv2.INTER_AREA); full=cv2.resize(f.clip(0,255).astype(np.uint8),None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).astype(np.float32); l=full[y0*K:y1*K,x0*K:x1*K]; w=np.zeros(full.shape[:2],np.float32); w[y0*K+45:y1*K-45,x0*K+45:x1*K-45]=1; w=cv2.GaussianBlur(w,(0,0),16)[...,None]; z=full.copy(); z[y0*K:y1*K,x0*K:x1*K]=y*MIX+l*(1-MIX); z=full*(1-w)+z*w; z=sharp(cv2.GaussianBlur(z,(0,0),1.3),.5,3.)
np.savez_compressed('sl3.npz',z.clip(0,255).astype(np.uint8)); cv2.imwrite('sl3.png',cv2.resize(z[y0*K:y1*K,x0*K:x1*K],(1080,968),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8))
