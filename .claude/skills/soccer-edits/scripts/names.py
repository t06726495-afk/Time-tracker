# word-flip Short: known name, then it flips to the reveal on the beat. usage: names.py shots.json out.mp4     (run from the work folder, which holds fonts/)
import cv2,numpy as np,subprocess,sys,json,os
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
T=json.load(open(sys.argv[1])); OUT=sys.argv[2]; W,H,FPS=1080,1440,30; sh=T['shots']; N=sh[-1]['b']; cv2.setNumThreads(1)
FT='fonts/montserrat-900.ttf'; F2='fonts/montserrat-800.ttf'; YN,YS=1118,1232
def frames(s):
    """the shot at 30 fps, with in-between frames blended by motion when it is slowed down"""
    n=s['b']-s['a']; sp=s.get('speed',1); wh=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','json',s['src']],capture_output=True).stdout)['streams'][0]; w,h=wh['width'],wh['height']
    b=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','1','-ss',str(s['t']),'-i',s['src'],'-t',str(n/FPS*sp+.12),'-vf','fps=60','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    f=np.frombuffer(b,np.uint8).reshape(-1,h,w,3); cw=int(h*.75)//2*2; tiny=[cv2.resize(x,(240,126)).astype(np.int16) for x in f]
    keep=[0]+[i for i in range(1,len(f)) if np.abs(tiny[i]-tiny[i-1]).mean()>.35]; ts=np.array(keep)/60; out=[]
    kx=np.array(s['kx'],float)
    def crop(im,t): c=np.interp(t,kx[:,0],kx[:,1])*w; x=np.clip(c-cw/2,0,w-cw); return cv2.getRectSubPix(im,(cw,h),(float(x+(cw-1)/2),(h-1)/2))
    for i in range(n):
        t=i/FPS*sp; j=int(np.searchsorted(ts,t+1e-6)-1); j=max(j,0)
        if s.get('blend') and j+1<len(ts) and ts[j+1]-ts[j]<.12 and sp<1:   # made-up in-between frames only when asked: they smear on close-ups
            a,c=f[keep[j]],f[keep[j+1]]; u=float((t-ts[j])/(ts[j+1]-ts[j]))
            if .08<u<.92:
                g=[cv2.cvtColor(cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for q in(a,c)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); fl=cv2.resize(d.calc(g[0],g[1],None),(w,h))*2
                yy,xx=np.mgrid[0:h,0:w].astype(np.float32); A=cv2.remap(a,xx-fl[...,0]*u,yy-fl[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); C=cv2.remap(c,xx+fl[...,0]*(1-u),yy+fl[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); im=cv2.addWeighted(A,1-u,C,u,0)
            else: im=a if u<=.08 else c
        else: im=f[keep[j]]
        out.append(crop(im,t/sp))
    return out
VG=1-.30*np.clip((np.hypot((np.arange(W)[None]-W/2)/(W/2),(np.arange(H)[:,None]-H/2)/(H/2))-.72)/.7,0,1)
BG=1-.52*np.clip((np.arange(H)[:,None]-820)/330,0,1)
SHADE=(VG*BG)[...,None].astype(np.float32)
def look(s,im,z):
    k=W/im.shape[1]*z; M=np.float32([[k,0,W/2-im.shape[1]*k/2],[0,k,H*.44-im.shape[0]*.44*k]]); im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    im+=(im-cv2.GaussianBlur(im,(0,0),2.4))*.45; im=255*np.power(np.clip(im/255,0,1),s.get('gam',.95)); im=(im-122)*1.10+122; g=im.mean(2,keepdims=True); im=g+(im-g)*1.16; return np.clip(im*SHADE,0,255)
def fit(t,font,mw,mh):
    z=mh
    while True:
        f=ImageFont.truetype(font,z)
        if sum(f.getlength(c)+3 for c in t)<=mw: return f
        z-=2
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def line(cv,t,f,cy,col,sy=1.,dy=0,al=1.,reveal=1.):
    """one centred line; sy squashes it for the flip, reveal wipes it in from the left"""
    if sy<=.03 or al<=0: return cv
    tw=sum(f.getlength(c)+3 for c in t)-3; hh=300; im=Image.new('L',(W,hh),0); d=ImageDraw.Draw(im); x=(W-tw)/2; b=f.getbbox('H'); y=hh/2-(b[1]+b[3])/2
    for c in t: d.text((x,y),c,font=f,fill=255); x+=f.getlength(c)+3
    a=np.array(im).astype(np.float32)/255
    if reveal<1: a*=np.clip(((W-tw)/2+tw*reveal-np.arange(W))/40+1,0,1)[None]
    if sy!=1: a=cv2.warpAffine(a,np.float32([[1,0,0],[0,sy,hh/2*(1-sy)]]),(W,hh))
    s1=np.clip(cv2.GaussianBlur(a,(0,0),4)*.75+cv2.GaussianBlur(a,(0,0),15)*.75,0,.82)*al; a=a*al; y0=int(round(cy+dy-hh/2)); r=cv[y0:y0+hh]; r=r*(1-s1[...,None]); r=r*(1-a[...,None])+np.float32(col[::-1])*a[...,None]; cv[y0:y0+hh]=r; return cv
def render(k):
    s=sh[k]; fr=frames(s); n=len(fr); real='sub' in s; out=[]; drop=k==2; last=k==len(sh)-1; f=fit(s['top'],FT,930,150)
    for i in range(n):
        r=n-i; p=(.17 if real else .10)*max(0,1-i/7)**2*(k>0)+(.12*max(0,1-i/9)**2 if drop else 0); im=look(s,fr[i],1.012+.045*i/n+p)
        if not real and k>0 and i<3: im=cv2.blur(im,([61,25,9][i],1))          # new player whips in
        if last and r<=2: im=cv2.blur(im,([95,35][r-1],1))
        fl=([.30,.12,.04] if drop else [.22,.10,.03])[i] if (real or drop) and i<3 else 0
        if fl: im=im+(255-im)*fl
        if real:
            e=[.25,.80,1.10,1.04][i] if i<4 else 1; im=line(im,s['top'],f,YN,hx(s['col']),sy=e)
            if i>=3: im=line(im,s['sub'],fit(s['sub'],F2,900,74),YS,(255,255,255),reveal=min(1,(i-2)/6))
        else:
            e={1:.35,2:.8}.get(r,1); e=e if k==0 or i>2 else [.55,1.08,1.03][i]; im=line(im,s['top'],f,YN,(255,255,255) if k else hx('#FFFFFF'),sy=e)
        if k==0:
            ty=[884,968]; a=[.35,.7][r-1] if r<3 else 1
            if T.get('tag'): im=line(im,T['tag'],fit(T['tag'],F2,900,T.get('tagsize',52)),T.get('tagy',806),(255,255,255),al=a)
            for t,y,c in zip(T['title'],ty,((255,255,255),hx(sh[0]['col']))): im=line(im,t,fit(t,FT,900,84),y,c,al=a)
        out.append(np.clip(im,0,255).astype(np.uint8).tobytes())
    p=f'{OUT}.{k:02d}.ts'; subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-threads','1',p],input=b''.join(out),check=True); return p
if __name__=='__main__':
    with Pool(4) as P: ps=P.map(render,range(len(sh)),chunksize=1)
    subprocess.run(['ffmpeg','-v','error','-y','-i','concat:'+'|'.join(ps),'-i',T['audio'],'-map','0:v','-map','1:a','-c:a','aac','-b:a','256k','-c:v','copy','-shortest','-movflags','+faststart',OUT],check=True); [os.remove(p) for p in ps]; print(OUT,N,'frames')
