# masks.py [name ...]: clean cutout masks at source size (IS-Net, two sizes of view, flipped and averaged)
import sys,os,cv2,numpy as np,onnxruntime as ort
R=os.environ.get('WORK','.').rstrip('/')+'/'; os.makedirs(R+'lvl/v3',exist_ok=True); os.chdir(R+'lvl/v3')
o=ort.SessionOptions(); o.intra_op_num_threads=2; o.enable_cpu_mem_arena=False; S=ort.InferenceSession(R+'two/ed/isnet.onnx',o); gi=S.get_inputs()[0].name; go=S.get_outputs()[0].name
def seg(a):
    q=cv2.resize(a[...,::-1],(1024,1024),interpolation=cv2.INTER_CUBIC).astype(np.float32).clip(0,255)/255-.5; m=S.run([go],{gi:q.transpose(2,0,1)[None]})[0].squeeze(); m=(m-m.min())/(m.max()-m.min()+1e-6); return cv2.resize(m,a.shape[1::-1],interpolation=cv2.INTER_AREA if a.shape[1]<1024 else cv2.INTER_CUBIC)
J={'lnf37':('../c_lnf37.png',(0,0,1280,720)),'lat62':('../c_lat62.png',(108,12,1172,708)),'car4':('../c_car4.png',(300,0,1280,720)),'byo163':('../c_byo163.png',(280,0,980,720)),'slide':('../v_slide.png',(440,0,1110,720)),'lnn108':('../c_lnn108.png',(0,60,700,720))}   # photo, and the box around the person
for n in sys.argv[1:] or J:
    f,b=J[n]; a=cv2.imread(f); c=a[b[1]:b[3],b[0]:b[2]]; m=(seg(c)+seg(c[:,::-1].copy())[:,::-1])/2; M=np.zeros(a.shape[:2],np.float32); M[b[1]:b[3],b[0]:b[2]]=m; cv2.imwrite(f'm_{n}.png',(M*255).clip(0,255).astype(np.uint8)); g=a.astype(np.float32)*M[...,None]+np.array((200,60,200),np.float32)*(1-M[...,None]); cv2.imwrite(f'mv_{n}.png',g.astype(np.uint8)); print(n,M.mean())
