# tall.py sharp|plain i n: cuts the game clips to a 1080x1920 picture that follows the player. sharp = cleaned with Real-ESRGAN first (modern clips only)
import cv2,sys,os,numpy as np
T=dict(   # clip: (first, last, top, bottom, {frame: middle of the window as a part of the width}, sharpen)
 aubrep=(9,56,.30,1.15,{11:.30,18:.34,25:.40,32:.45,39:.49,46:.53,52:.58,56:.60},1),
 aub=(7,103,.04,.88,{7:.30,32:.36,44:.38,60:.35,70:.37,80:.395,92:.415,103:.43},1),
 aubrun=(9,112,.0,.86,{9:.22,22:.25,35:.42,50:.53,65:.52,80:.53,95:.52,110:.60},1),
 aubkick=(50,142,.02,.87,{50:.52,80:.52,95:.56,110:.62,125:.68,140:.70},1),
 aubwin=(4,50,.0,.87,{4:.40,11:.49,18:.61,25:.67,32:.68,40:.76,50:.78},1),
 catch=(20,262,.36,1.11,{0:.66,44:.82,66:.82,80:.66,99:.45,110:.30,121:.24,132:.32,143:.38,154:.46,165:.60,176:.65,187:.66,198:.63,209:.58,220:.60,231:.60,262:.62},0),
 strip=(60,350,.185,1.0,{60:.45,95:.45,110:.30,125:.54,140:.54,155:.50,170:.45,185:.44,200:.42,215:.44,230:.64,245:.58,255:.50,265:.46,272:.43,280:.41,290:.44,300:.50,320:.52,350:.50},0))
def fillbot(g,line,seed=0):
    # below the real picture: plain grass, never a mirror image (a mirror shows upside-down players)
    line=int(line); b=60; src=g[line-420:line-4].astype(np.float32); m=((src[...,1]>src[...,2]*1.06)&(src[...,1]>src[...,0]*1.25)&(src.max(2)<175)).astype(np.float32)
    wy=np.linspace(.25,1,len(src))[:,None]; m*=wy; k=lambda v:cv2.GaussianBlur(v.reshape(1,-1).astype(np.float32),(0,0),170,borderType=cv2.BORDER_REPLICATE).ravel()
    d=k(m.sum(0))+1e-3; row=np.stack([k((src[...,c]*m).sum(0))/d for c in range(3)],-1); H=1920-line+b; r=np.random.default_rng(seed)
    n=cv2.resize(r.normal(0,1,(H//5+1,1080//9+1)).astype(np.float32),(1080,H),interpolation=cv2.INTER_CUBIC)*2.2+r.normal(0,1.2,(H,1080)); f=row[None]+n[...,None]
    a=np.clip(np.arange(H)/b,0,1); a=(a*a*(3-2*a))[:,None,None]; o=g.astype(np.float32); o[line-b:]=o[line-b:]*(1-a)+f*a; return o.clip(0,255).astype(np.uint8)
LINE=dict(catch=1521,aubrep=1580)
if __name__=='__main__':
    mode,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); J=[(c,f) for c,v in T.items() if (v[5] or mode=='plain') for f in range(v[0],v[1]+1)][i::n]
    if mode=='sharp':
        import onnxruntime as ort; cv2.setNumThreads(1); o=ort.SessionOptions(); o.intra_op_num_threads=1; s=ort.InferenceSession('../ed/sr.onnx',o); nm=s.get_inputs()[0].name
    for c,f in J:
        a0,b0,top,bot,K,sh=T[c]; p=f'clip/{c}/{f:04d}.jpg'; d=f'tc/{c}'; q=f'{d}/{f:04d}.jpg'; ok=q[:-4]+'.ok'; os.makedirs(d,exist_ok=True)
        if os.path.exists(ok) or not os.path.exists(p): continue
        a=cv2.imread(p); h,w=a.shape[:2]; a=a[:int(h*.955)] if c=='catch' else a; y0,vh=h*top,h*(bot-top); vw=vh*9/16; fx=float(np.interp(f,list(K),list(K.values()))); x0=min(w-vw,max(0,w*fx-vw/2)); k=1920/vh
        crop=lambda W_,H_:cv2.warpAffine(a,np.float32([[W_/vw,0,-x0*W_/vw],[0,H_/vh,-y0*H_/vh]]),(W_,H_),flags=cv2.INTER_CUBIC if W_>vw else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101); g=crop(1080,1920)
        if mode=='sharp':
            r=s.run(None,{nm:(crop(324,576)[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1].clip(0,1)*255
            g=(cv2.resize(r.astype(np.float32),(1080,1920),interpolation=cv2.INTER_AREA)*.65+g*.35).clip(0,255).astype(np.uint8)
        elif not sh: g=cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),4),-.45,0)
        if c in LINE: g=fillbot(g,LINE[c],f)
        cv2.imwrite(q[:-4]+'.tmp.jpg',g,[1,94]); os.replace(q[:-4]+'.tmp.jpg',q); mode=='sharp' and open(ok,'w').close()
    print('done',mode,i)
