# cut.py: builds each Short's voice track out of lines Liam already recorded for the three long videos (no new voice credits). Pauses are shortened, his speed never changes
import json,sys,numpy as np,scipy.io.wavfile as wf
from itertools import groupby
B='WORK/'
SRC=dict(l=(B+'lost/ed/voice.wav',B+'lost/ed/words.json'),o=(B+'two/ed2/voice_o.wav',B+'two/ed2/words_o.json'),n=(B+'two/ed2/voice_n.wav',B+'two/ed2/words_n.json'))
L_=lambda s:[(a.rsplit('.',1)[0],int(a.rsplit('.',1)[1]),float(g)) for a,g in (x.split('/') for x in s.split())]   # paragraph.sentence/pause before it
CUT=dict(
 slide=('o',L_('N0.0/0 N0.1/.20 a0.1/.42 a0.2/.20 a1.0/.24 a1.1/.20 a1.2/.24 a2.0/.34 a2.1/.22 a3.0/.34 a3.1/.20 a4.0/.34 a4.1/.24'),{}),
 fake=('o',L_('N0.6/0 N0.7/.30 d0.0/.44 d0.1/.24 d1.0/.26 d1.1/.24 d1.2/.26 d2.0/.34 d2.1/.20 d2.2/.24 d2.4/.26 d3.0/.34 d4.0/.28 d4.1/.22 d4.2/.24'),{'N0.6':1}),
 picks=('n',L_('N0.3/0 N0.4/.22 N0.5/.34 N0.6/.34 N0.7/.40 N0.8/.22 N0.9/.36 N0.10/.20 N1.0/.38 f4.0/.34 f4.1/.22 f4.2/.24 f4.3/.22 f4.4/.22 L0.0/.40'),{"L0.0":1}),
 trade=('n',L_('e5.0/0 e0.0/.42 e0.1/.20 e1.0/.28 e1.1/.14 e1.2/.12 e1.3/.10 e1.4/.12 e2.0/.34 e2.1/.22 e2.2/.24 e3.0/.34 e3.1/.18 e3.2/.28 e4.0/.34 e4.1/.26 e4.2/.24'),{'e5.0':1}),
 prothro=('l',L_('64.2/0 64.3/.24 60.1/.46 60.2/.18 60.3/.22 60.4/.22 60.5/.24 61.0/.32 61.1/.22 61.2/.22 62.0/.28 62.1/.26 62.2/.24 62.3/.34 63.3/.40'),{}),
 clarett=('l',L_('30.1/0 30.2/.22 30.3/.26 31.0/.38 31.1/.20 31.2/.22 31.3/.24 32.1/.30 34.3/.24 35.0/.28 35.1/.24 36.2/.42 36.3/.34'),{}))   # last part: first words dropped
_s={}
def load(k):
    if k not in _s:
        SR,A=wf.read(SRC[k][0]); A=A.astype(np.float32); A=A if A.ndim==1 else A.mean(1); A=A/np.abs(A).max(); WD=json.load(open(SRC[k][1])); P={}
        for q_,g in groupby(WD,key=lambda q:q[3]+str(q[4])):
            c=[]; P.setdefault(q_,[])
            for q in g:
                c.append(q)
                if q[0][-1] in '.?!' and q[0] not in ('T.J.',): P[q_].append(c); c=[]
        _s[k]=(SR,A,WD,P,np.convolve(A**2,np.ones(480)/480,'same')**.5)
    return _s[k]
if __name__=='__main__':
    for n,(src,L,dr) in CUT.items():
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        SR,A,WD,P,HP=load(src)
        def offset(t,lim):
            e=t
            while e<lim-.05 and HP[int((e-.01)*SR):int(min(e+.15,lim-.06)*SR)+1].max()>.0045: e+=.01
            return min(e+.03,max(t,lim-.04))
        def onset(t,lim):
            e=t
            while e>lim+.05 and HP[int((e-.04)*SR):int(e*SR)].max()>.0045: e-=.01
            return max(e-.02,min(t,lim+.02))
        o=[]; W=[]; t=0.
        def add(x): f=int(.006*SR); x=x.copy(); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); o.append(x)
        for k,i,g in L:
            s=P[k][i][dr.get(f'{k}.{i}',0):]; i0=WD.index(s[0]); i1=WD.index(s[-1]); pv=WD[i0-1][2] if i0 else 0; nx=WD[i1+1][1] if i1+1<len(WD) else 1e9
            a=onset(s[0][1],pv) if f'{k}.{i}' not in dr else s[0][1]-.015; b=offset(s[-1][2],nx)
            if g: z=int(max(.03,g-.17)*SR); o.append(np.zeros(z,np.float32)); t+=z/SR
            seg=[]; st=a
            for x,y in zip(s,s[1:]):
                if y[1]-x[2]>.30:
                    e_=offset(x[2],y[1]); q_=onset(y[1],x[2])
                    if q_-e_>.10: seg.append((st,e_+.05)); st=q_-.05
            seg.append((st,b))
            if n=='prothro' and (k,i)==('60',1):   # "Three weeks earlier," made of words he already said
                sys.path.insert(0,B+'lost/sh'); import os; d=os.getcwd(); os.chdir(B+'lost/sh'); sys.modules.pop('cut',None); import splice; z=splice.THREE(); os.chdir(d)
                W+=[['Three',t,t+.20,k,i],['weeks',t+.21,t+.42,k,i],['earlier,',t+.44,t+len(z)/SR-.02,k,i]]; add(z); t+=len(z)/SR; z=np.zeros(int(.08*SR),np.float32); o.append(z); t+=len(z)/SR
            if n=='clarett' and (k,i)==('36',2): z=A[int(135.155*SR):int(135.243*SR)]; W.append(['But',t,t+len(z)/SR,k,i]); add(z); t+=len(z)/SR; s=s[1:]; seg[0]=(428.244,seg[0][1])
            for j,(x,y) in enumerate(seg):
                for q in s:
                    if x-1e-6<=q[1]<y or (q is s[0] and j==0): W.append([q[0],round(t+max(q[1],x)-x,3),round(t+min(q[2],y)-x,3),k,i])
                z=A[int(x*SR):int(y*SR)]; add(z); t+=len(z)/SR
        v=np.concatenate([np.zeros(int(.06*SR),np.float32)]+o); W=[[q[0],round(q[1]+.06,3),round(q[2]+.06,3),*q[3:]] for q in W]
        wf.write(f'{n}_v.wav',SR,v); json.dump(W,open(f'{n}_w.json','w')); print(n,round(len(v)/SR,2),'s',len(W),'words |',' '.join(q[0] for q in W)[:2000]); print()
