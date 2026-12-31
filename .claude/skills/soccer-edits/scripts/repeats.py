# is any shot in a new edit also in an older video? usage: repeats.py shots.json older1.mp4 older2.mp4 ...
# matches picture details (ORB + homography). Two shots lifted from the older videos are scored first as a yardstick: a real repeat scores near them, new clips far lower.
# also prints the biggest frame jump inside each shot, which gives away a hidden cut. A high score is only a hint: look at both frames before believing it.
import json,sys,subprocess,os,numpy as np,cv2
from multiprocessing import Pool
cv2.setNumThreads(1)
def size(f): c=cv2.VideoCapture(f); return int(c.get(3)),int(c.get(4)),c.get(7)/max(c.get(5),1)
def raw(src,t,d,vf,w,h):
    p=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','1']+(['-ss',str(t),'-t',str(d)] if d else [])+['-i',src,'-vf',vf+f',scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,h,w)
def feats(L):
    o=cv2.ORB_create(1200,1.2,8,12,0,2,cv2.ORB_HARRIS_SCORE,21,7); return [(lambda k,d:(np.float32([q.pt for q in k]) if k else None,d))(*o.detectAndCompute(f,None)) for f in L]
def old(v): return v,feats(raw(v,0,0,'fps=3,crop=iw:ih*.62:0:ih*.10',560,460))
def shot(x):
    w,h,_=size(x['src']); cw=min(w,h*.75); k=x['kx'][len(x['kx'])//2][1]*w; u=(x['b']-x['a'])/30*x.get('speed',1)
    return dict(name=x['name'],src=x['src'],t=x['t'],d=u,crop=[int(max(0,min(w-cw,k-cw/2))),0,int(cw),int(h*.72)])
def jump(s):
    x,y,w,h=s['crop']; m=raw(s['src'],s['t'],s['d'],f'fps=30,crop={w}:{h}:{x}:{y}',96,72).astype(np.float32); a=np.abs(np.diff(m,axis=0)).mean((1,2)); k=int(np.argmax(a)); return f"{s['name'][:44]:44s} biggest frame jump {a.max():5.1f} (typical {np.median(a):4.1f}) at +{(k+1)/30:.2f}s"
def best(a):
    s,refs=a; x,y,w,h=s['crop']; q=feats(raw(s['src'],s['t'],s['d'],f'fps=2.5,crop={w}:{h}:{x}:{y}',520,int(520*h/w))); bf=cv2.BFMatcher(cv2.NORM_HAMMING); b=(0,'',0)
    for n,F in refs:
        for i,(rp,rd) in enumerate(F):
            if rd is None or len(rd)<20: continue
            for qp,qd in q:
                if qd is None: continue
                g=[m[0] for m in bf.knnMatch(qd,rd,k=2) if len(m)==2 and m[0].distance<.75*m[1].distance]
                if len(g)<12: continue
                M,k=cv2.estimateAffinePartial2D(qp[[m.queryIdx for m in g]],rp[[m.trainIdx for m in g]],ransacReprojThreshold=4); c=int(k.sum()) if k is not None else 0
                if c>b[0]: b=(c,os.path.basename(n),i/3)
    return s['name'],b
if __name__=='__main__':
    sh=[shot(x) for x in json.load(open(sys.argv[1]))['shots']]; vids=sys.argv[2:]; ct=[]
    for v in vids[:2]: w,h,d=size(v); ct.append(dict(name='YARDSTICK '+os.path.basename(v),src=v,t=d*.45,d=.5,crop=[int(w*.08),int(h*.12),int(w*.84),int(h*.55)]))
    with Pool(max(2,(os.cpu_count() or 2)-1)) as P:
        print('\n'.join(P.map(jump,sh)),flush=True); refs=P.map(old,vids,chunksize=1); print('older videos',len(refs),'frames',sum(len(f) for _,f in refs))
        for n,b in P.imap(best,[(s,refs) for s in ct+sh]): print(f"{n[:44]:44s} best match {b[0]:4d} pts  {b[1]} @{b[2]:.1f}s",flush=True)
