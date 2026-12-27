# voice.py: tighten pauses, join sections, set tempo. Writes voice.wav (48k mono) + words.json [[word,start,end,section]]
import json,subprocess,numpy as np,scipy.io.wavfile as wf
SR=48000; TEMPO=1.14; S=json.load(open('script.json')); TAKE=json.load(open('takes.json')) if __import__('os').path.exists('takes.json') else {'O':'O_b'}
END={'6':'Rice.'}                      # drop everything after this word
GAPB={'8':.42,'7':.30,'6':.30,'5':.30,'4':.30,'3':.30,'2':.30,'1':.55,'E':.62}   # silence before a section (before tempo)
KEEP={('O','man...'):.42,('O','two.'):.40,('1','one...'):1.15}   # pauses kept long on purpose
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
out=[];T=0;W=[];n=SR//100
for k in S:
    f='vo/'+TAKE.get(k,k); a=load(f+'.mp3'); ws=[w for w in json.load(open(f+'.w.json'))]
    if k in END: i=[w[0] for w in ws].index(END[k]); a=a[:int((ws[i+1][1]-.02)*SR)]; ws=ws[:i+1]
    a*=.1/np.sqrt((a**2).mean()); r=20*np.log10(np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1))+1e-6); q=r<np.percentile(r,95)-30
    nz=np.where(~q)[0]; lo,hi=max(0,nz[0]-3),min(len(q),nz[-1]+8); segs=[];i=lo;st=lo
    while i<hi:
        if q[i]:
            j=i
            while j<hi and q[j]: j+=1
            p=(j-i)/100
            if p>=.15 and j<hi:
                mid=(i+j)/200; prev=[w for w in ws if w[1]<mid]; key=(k,prev[-1][0]) if prev else None; tgt=KEEP.get(key,.13+.10*min(p,1)); drop=p-tgt
                if drop>.01: h=tgt/2; segs.append((st/100,i/100+h)); st=int(round((j/100-h)*100))
                elif tgt>p: segs.append((st/100,mid,tgt-p)); st=int(round(mid*100))
            i=j
        else: i+=1
    segs.append((st/100,hi/100)); g=GAPB.get(k,0); out.append(np.zeros(int(g*SR),np.float32)); T+=g; mp=[]
    for s in segs:
        x=a[int(s[0]*SR):int(s[1]*SR)].copy(); m=int(.006*SR); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m); mp.append((s[0],s[1],T)); out.append(x); T+=len(x)/SR
        if len(s)>2: out.append(np.zeros(int(s[2]*SR),np.float32)); T+=s[2]
    def m2(t):
        for s0,s1,b in mp:
            if t<s0: return b
            if t<=s1: return b+t-s0
        return mp[-1][2]+mp[-1][1]-mp[-1][0]
    W+=[[w,m2(x)/TEMPO,m2(y)/TEMPO,k] for w,x,y in ws]
v=np.concatenate(out); p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=v.tobytes(),capture_output=True); v=np.frombuffer(p.stdout,np.float32)
wf.write('voice.wav',SR,v); json.dump(W,open('words.json','w')); print('voice %.1fs'%(len(v)/SR),len(W),'words wpm %.0f'%(len(W)/(len(v)/SR)*60)); print({k:round([w for w in W if w[3]==k][0][1],2) for k in S})
# --- a real silence before "speed." so the music can stop and drop
GAP=.85; i=[j for j,w in enumerate(W) if w[3]=='1' and w[0]=='speed.'][0]; t=W[i][1]; e=np.convolve(v**2,np.ones(480)/480,'same'); a0,a1=int((t-.28)*SR),int((t+.04)*SR); c=a0+int(np.argmin(e[a0:a1])); m=int(.012*SR); x,y=v[:c].copy(),v[c:].copy(); x[-m:]*=np.linspace(1,0,m); y[:m]*=np.linspace(0,1,m)
v=np.concatenate([x,np.zeros(int(GAP*SR),np.float32),y]); W=[[w,s+(GAP if j>=i else 0),f+(GAP if j>=i else 0),k] for j,(w,s,f,k) in enumerate(W)]
wf.write('voice.wav',SR,v); json.dump(W,open('words.json','w')); print('with gap %.2fs, cut at %.2f, speed. at %.2f'%(len(v)/SR,c/SR,W[i][1]))
