# cut.py: builds each Short's voice track out of lines Liam already recorded for the long video (no new voice credits). Pauses are shortened, his speed never changes
import json,numpy as np,scipy.io.wavfile as wf
from itertools import groupby
SR,A=wf.read('../ed/voice.wav'); A=A.astype(np.float32); A=A/np.abs(A).max() if A.dtype!=np.float32 or np.abs(A).max()>1.5 else A
WD=json.load(open('../ed/words.json')); P={}
for k,g in groupby(WD,key=lambda q:q[3]+str(q[4])):
    c=[]; P.setdefault(k,[])
    for q in g:
        c.append(q)
        if q[0][-1] in '.?!': P[k].append(c); c=[]
# (paragraph, sentence number, pause before it)
CUT=dict(
 dyer=[('70',0,.0),('70',1,.22),('70',2,.24),('71',0,.34),('71',1,.26),('71',2,.30),('71',3,.26),('72',0,.26),('73',0,.42),('73',1,.24),('73',2,.26),('73',3,.24),('74',0,.26),('74',1,.26),('74',2,.34)],
 prothro=[('64',2,.0),('64',3,.24),('60',1,.46),('60',2,.20),('60',3,.24),('60',4,.24),('60',5,.24),('61',0,.34),('61',1,.24),('61',2,.24),('62',0,.28),('62',1,.26),('62',2,.24),('62',3,.34),('63',2,.40),('63',3,.36)],
 clarett=[('30',1,.0),('30',2,.24),('30',3,.28),('31',0,.38),('31',1,.22),('31',2,.24),('31',3,.26),('32',1,.30),('34',0,.28),('34',3,.24),('35',0,.26),('35',1,.24),('36',2,.42),('36',3,.34)])
TAIL=3.7   # room for the end card
HP=np.convolve(A**2,np.ones(480)/480,'same')**.5   # loudness every sample, 10 ms window
def offset(t,lim):   # where the sound of a word really ends (the word list ends too early: it cuts the s off "points")
    e=t
    while e<lim-.05 and HP[int((e-.01)*SR):int(min(e+.15,lim-.06)*SR)+1].max()>.0045: e+=.01
    return min(e+.03,max(t,lim-.04))
def onset(t,lim):
    e=t
    while e>lim+.05 and HP[int((e-.04)*SR):int(e*SR)].max()>.0045: e-=.01
    return max(e-.02,min(t,lim+.02))
if __name__=='__main__':
    import splice
    for n,L in CUT.items():
        o=[]; W=[]; t=0.
        def add(x): 
            global_f=int(.006*SR); x=x.copy(); x[:global_f]*=np.linspace(0,1,global_f); x[-global_f:]*=np.linspace(1,0,global_f); o.append(x)
        for k,i,g in L:
            s=P[k][i]; i0=WD.index(s[0]); i1=WD.index(s[-1]); pv=WD[i0-1][2] if i0 else 0; nx=WD[i1+1][1] if i1+1<len(WD) else 1e9
            a=onset(s[0][1],pv); b=offset(s[-1][2],nx)
            if g: z=int(max(.03,g-.17)*SR); o.append(np.zeros(z,np.float32)); t+=z/SR
            # inside the sentence: a long pause becomes a short one, measured from where the sound really stops
            seg=[]; st=a
            for x,y in zip(s,s[1:]):
                if y[1]-x[2]>.30:
                    e_=offset(x[2],y[1]); q_=onset(y[1],x[2])
                    if q_-e_>.10: seg.append((st,e_+.05)); st=q_-.05
            seg.append((st,b))
            # new openings made of words he already said (splice.py)
            if n=='prothro' and (k,i)==('60',1): z=splice.THREE(); W+=[['Three',t,t+.20,k,i],['weeks',t+.21,t+.42,k,i],['earlier,',t+.44,t+len(z)/SR-.02,k,i]]; add(z); t+=len(z)/SR; z=np.zeros(int(.10*SR),np.float32); o.append(z); t+=len(z)/SR
            if n=='clarett' and (k,i)==('36',2): z=splice.BUT('a'); W.append(['But',t,t+len(z)/SR,k,i]); add(z); t+=len(z)/SR; s=s[1:]; seg[0]=(428.244,seg[0][1])
            for j,(x,y) in enumerate(seg):
                for q in s:
                    if x-1e-6<=q[1]<y or (q is s[0] and j==0): W.append([q[0],round(t+max(q[1],x)-x,3),round(t+min(q[2],y)-x,3),k,i])
                z=A[int(x*SR):int(y*SR)]; add(z); t+=len(z)/SR
        v=np.concatenate(o); v=np.concatenate([np.zeros(int(.10*SR),np.float32),v]); W=[[q[0],q[1]+.10,q[2]+.10,q[3],q[4]] for q in W]; W=[[q[0],round(q[1],3),round(q[2],3),*q[3:]] for q in W]; assert len(W)==sum(len(P[k][i]) for k,i,_ in L)+3*(n=='prothro')
        wf.write(f'{n}_v.wav',SR,v); json.dump(W,open(f'{n}_w.json','w')); print(n,'voice ends',round(len(v)/SR,2),'total',round(len(v)/SR+TAIL,2)); 
