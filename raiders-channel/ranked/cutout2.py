# cutout.py name=src[@x0,y0,x1,y1] ...  -> cut/name.png with transparent background (IS-Net general use, Apache-2.0)
import sys, json, numpy as np, onnxruntime as ort
from PIL import Image
S={**json.load(open('yt_a.json'))}
try: S.update(json.load(open('yt_b.json')))
except Exception: pass
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; s=ort.InferenceSession('cut/isnet.onnx',o); inp=s.get_inputs()[0]; print(inp.name,inp.shape,flush=True)
for a in sys.argv[1:]:
    n,src=a.split('='); src,_,box=src.partition('@'); k,i=src.rsplit(':',1); im=Image.open(S[k]['f'][int(i)]).convert('RGB')
    if box: im=im.crop([int(v) for v in box.split(',')])
    x=np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255; x=(x-.5).transpose(2,0,1)[None].astype(np.float32)
    y=s.run([s.get_outputs()[0].name],{inp.name:x})[0].squeeze(); y=(y-y.min())/(y.max()-y.min()+1e-6)
    m=Image.fromarray((y*255).clip(0,255).astype('uint8')).resize(im.size,Image.LANCZOS); r=im.convert('RGBA'); r.putalpha(m); b=m.point(lambda v:255*(v>40)).getbbox(); r.crop(b).save(f'cut/{n}.png'); print(n,b,flush=True)
