# voice_new.py: the opening: joins takes Nd and Nb, squeezes the pauses, never changes the speed -> intro3.wav, intro3_words.json (copy to words_i.json)
import json,subprocess,numpy as np,scipy.io.wavfile as wf,re
SR=48000; out=[];T=.12; W=[]; out.append(np.zeros(int(.12*SR),np.float32))
GAPS={'Na':[.26,.24,.26,.20,.30,.12,.12],'Nb':[]}
def take(k,cap,special):
    global T
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../vo/{k}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())
    el=[w for w in json.load(open(f'../vo/{k}.w.json')) if not w[0].startswith('[')]; n=SR//100; r=20*np.log10(np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1))+1e-6); th=np.percentile(r,95)-30; q=r<th; nz=np.where(~q)[0]; lo,hi=max(0,nz[0]-3),min(len(q),nz[-1]+12); segs=[];st=lo;u=lo; info=[]
    while u<hi:
        if q[u]:
            v=u
            while v<hi and q[v]: v+=1
            d=(v-u)/100
            if d>=.16 and v<hi:
                i=max([j for j in range(len(el)) if el[j][1]<(u+v)/200] or [0]); tgt=min(d,special.get(re.sub('[^a-z0-9]','',el[i][0].lower()),cap)); info.append((el[i][0],round(d,2),tgt)); segs.append((st/100,u/100+min(tgt,d)/2,max(0,tgt-d))); st=v-int(min(tgt,d)*50)
            u=v
        else: u+=1
    segs.append((st/100,hi/100,0)); mp=[]
    for x,y,ex in segs:
        z=a[int(x*SR):int(y*SR)].copy(); f=int(.004*SR); z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); mp.append((x,y,T)); out.append(z); T+=len(z)/SR
    def m2(t):
        for x,y,b in mp:
            if t<x: return b
            if t<=y: return b+t-x
        return mp[-1][2]+mp[-1][1]-mp[-1][0]
    for w,s,e in el: W.append([w,round(m2(s),3),round(max(m2(e),m2(s)+.05),3),'N',0 if k!='Nb' else 1])
    print(k,info)
take('Nd',.16,{'nfl':.24,'heisman':.24,'believe':.24,'freshman':.26,'title':.18}); T+=.26; out.append(np.zeros(int(.26*SR),np.float32))
take('Nb',.16,{'then':.20,'all':1.20,'nfl':.28,'fifteen':.34,'guy':.26})
v=np.concatenate(out); wf.write('intro3.wav',SR,v); json.dump(W,open('intro3_words.json','w')); print(round(len(v)/SR,2))
