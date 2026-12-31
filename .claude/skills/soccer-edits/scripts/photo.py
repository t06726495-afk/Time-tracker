# makes a still photo move: sharpen (Real-ESRGAN), cut the player out (IS-Net), then push the player in a little faster than the background.
# usage: photo.py photo.jpg out.mp4 seconds [x,y,w,h crop in photo pixels]      run from the work folder; the models are fetched once into photo/
# YouTube stills have a thin black line top and bottom: start the crop at y 6 and stop 6 before the end
# look at OUT-cut.png next to the output (sharpened | cut out on green | empty background): bad edge round the player = do not use the photo
import sys,os,subprocess,numpy as np,cv2,onnxruntime as ort,urllib.request as u
src,out,sec=sys.argv[1:4]; W,H,FPS=1080,1440,30; os.makedirs('photo',exist_ok=True)
def model(name,url):
    p='photo/'+name
    if not os.path.exists(p): u.urlretrieve('https://huggingface.co/'+url,p+'.part'); os.rename(p+'.part',p)
    return ort.InferenceSession(p,providers=['CPUExecutionProvider'])
im=cv2.imread(src); h,w=im.shape[:2]
if len(sys.argv)>4: x,y,cw,ch=map(int,sys.argv[4].split(','))
else: cw=min(w,int(h*.75)); ch=min(h,int(cw/.75)); x,y=(w-cw)//2,(h-ch)//2
im=im[y:y+ch,x:x+cw]; k=min(cw/3,ch/4); cw,ch=int(k*3),int(k*4); im=im[:ch,:cw]
def sharpen(a):
    s=model('realesrgan.onnx','bukuroo/RealESRGAN-ONNX/resolve/main/real-esrgan-x4plus-128.onnx'); n=s.get_inputs()[0].name; T,p=128,12; st=T-2*p   # tiles overlap so no seams show
    a=cv2.copyMakeBorder(a,p,T,p,T,cv2.BORDER_REFLECT_101); h,w=a.shape[0]-p-T,a.shape[1]-p-T; o=np.zeros((h*4+4*T,w*4+4*T,3),np.uint8)
    for y in range(0,h,st):
        for x in range(0,w,st):
            t=a[y:y+T,x:x+T,::-1].astype(np.float32).transpose(2,0,1)[None]/255; r=np.clip(s.run(None,{n:t})[0][0].transpose(1,2,0)[...,::-1]*255,0,255).astype(np.uint8); o[y*4:(y+st)*4,x*4:(x+st)*4]=r[p*4:-p*4,p*4:-p*4]
    return o[:h*4,:w*4]
if ch<1300: im=sharpen(im)
im=cv2.resize(im,(W*5//4,H*5//4),interpolation=cv2.INTER_AREA if im.shape[0]>H*5//4 else cv2.INTER_CUBIC); h,w=im.shape[:2]
s=model('isnet.onnx','imgly/isnet-general-onnx/resolve/main/onnx/model.onnx'); i=s.get_inputs()[0]; t=(cv2.resize(im,(1024,1024))[...,::-1].astype(np.float32)/255-.5).transpose(2,0,1)[None]
m=np.squeeze(s.run(None,{i.name:t})[0]).astype(np.float32); m=m if m.ndim==2 else m[0]; m=(m-m.min())/(np.ptp(m)+1e-6); m=np.clip(cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),1.2),0,1)
inside=cv2.erode((m>.12).astype(np.uint8),np.ones((25,25),np.uint8),borderValue=1); m=np.maximum(np.clip((m-.08)/.6,0,1),cv2.GaussianBlur(inside.astype(np.float32),(0,0),5)*(m>.12))   # solid body, soft edge: a half see-through shirt would ghost
hole=cv2.dilate((m>.05).astype(np.uint8),np.ones((45,45),np.uint8)); q=6; sm=cv2.inpaint(cv2.resize(im,(w//q,h//q),interpolation=cv2.INTER_AREA),cv2.resize(hole,(w//q,h//q),interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA)   # background without the player, so nobody shows up twice
sm=cv2.GaussianBlur(cv2.resize(sm,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),6); e=cv2.GaussianBlur(hole.astype(np.float32),(0,0),12)[...,None]; bg=im*(1-e)+sm*e
cv2.imwrite(os.path.splitext(out)[0]+'-cut.png',np.hstack([im,(im*m[...,None]+np.float32([0,200,0])*(1-m[...,None])).astype(np.uint8),bg.astype(np.uint8)])[::2,::2])
ys,xs=np.nonzero(m>.5); cx,cy=(xs.mean(),ys.max()) if len(xs) else (w/2,h); fg=np.dstack([im*m[...,None],m*255]).astype(np.float32)
def at(a,z,px,py): b=W/w; return cv2.warpAffine(a,np.float32([[b*z,0,b*px*(1-z)],[0,b*z,b*py*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
n=round(float(sec)*FPS); f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for j in range(n):
    v=j/max(1,n-1); v=1-(1-v)**1.6; B=at(bg.astype(np.float32),1+.03*v,w/2,h/2); F=at(fg,1+.09*v,cx,cy); A=F[...,3:]/255; f.stdin.write(np.clip(B*(1-A)+F[...,:3],0,255).astype(np.uint8).tobytes())
f.stdin.close(); f.wait(); print(out,n,'frames, player covers %.0f%% of the picture'%(100*(m>.5).mean()))
