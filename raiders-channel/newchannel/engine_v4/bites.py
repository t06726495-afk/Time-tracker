# bites.py v : drops short real sound bites (coaches, announcers) into the gaps between Liam's sentences.
# It never touches his voice: it only opens a gap, moves everything after it, and writes voice_v.wav, words_v.json and bites_v.json
import sys,json,subprocess,os,numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt
SR=48000; X='WORK/lost/x/'
# key: file, start, end, lead-in room sound, tail room sound, noise cut (dB), [(word, seconds after the start)]
B=dict(
 feet=('A',62.60,65.62,.0,.20,4,[("HE'S",.04),('STILL',.20),('ON',.34),('HIS',.44),('FEET!',.55),('40,',.92),('35,',1.10),('30,',1.78),('25!',2.25)]),
 spun=('A',56.22,62.06,.25,.0,4,[('INSIDE',.04),('HANDOFF',.40),('TO',1.14),('DYER,',1.33),('SPUN',1.76),('AROUND',2.16),('AT',2.52),('THE',2.72),('45,',2.86),('AND',3.45),("HE'S",4.94),('STILL',5.14),('ON',5.28),('HIS',5.40),('FEET!',5.52)]),
 dead=('A',66.00,67.86,.0,.10,4,[('THEY',.02),('NEVER',.10),('WHISTLED',.26),('IT',.58),('DEAD!',.72),('THOUGHT',1.38),('HE',1.47),('WAS',1.58),('DOWN.',1.68)]),
 wins=('A',127.0,130.15,.0,.25,2,[('IT',.05),('IS',.30),('GOOD!',.68),('AUBURN',2.06),('WINS!',2.30)]),
 back=('C',26.40,30.30,.0,.10,4,[('HE',.05),('CATCHES',.12),('IT',.24),('OFF',.32),('HIS',.56),('BACK,',.74),('HOLDS',1.62),('ON',1.82),('TO',2.0),('THE',2.1),('FOOTBALL.',2.18),("THAT'S",3.14),('INCREDIBLE.',3.38)]),
 pick=('S',4.45,10.02,.25,.10,4,[('THROWS',.0),('IT',.20),('TO',.98),('THE',1.10),('END',1.26),('ZONE,',1.44),('AND',1.92),('IT',2.48),('IS',2.74),('PICKED',3.0),('OFF!',3.20),('PICKED',3.82),('OFF',4.28),('BY',4.52),('SEAN',4.88),('TAYLOR.',5.16)]),
 play=('S',21.62,24.08,.0,.15,4,[('MAURICE',.04),('CLARETT,',.78),('WITH',1.28),('THE',1.44),('PLAY',1.60),('OF',1.90),('THE',2.04),('GAME.',2.14)]),
 foot=('P',.0,3.20,.0,.15,0,[('THIS',.02),('IS',.21),('THE',.33),('FOOTBALL',.49),('DEATH',.85),('OF',1.23),('MARCUS',1.99),('LATTIMORE.',2.67)]),
 mom=('P',41.72,46.45,.0,.15,0,[('MY',.06),('MOM',.13),('COMES',.34),('IN',.73),('THERE,',.90),('SO',1.20),('I',1.42),('BREAK',1.58),('DOWN',1.77),('EVEN',2.06),('MORE.',2.30),('MY',2.77),('DAD',2.91),('COMES',3.14),('IN',3.51),('THERE.',3.70),('MORE',4.10),('TEARS.',4.34)]),
 gat1=('G',58.80,61.66,.0,.05,4,[("DON'T",.04),('RUN',.98),('AROUND',1.24),('A',1.68),('FLORIDA',2.04),('GATOR.',2.30)]),
 gat2=('G',62.40,65.50,.0,.15,4,[('RUN',.04),('THROUGH',.36),('A',.92),('FLORIDA',1.98),('GATOR.',2.26)]),
 soon=('D',2.62,6.66,.0,.15,6,[('MAKE',.02),('SURE',.28),("Y'ALL",.55),('WILL',1.70),('SEE',1.94),('ME',2.18),('AT',2.48),('THE',2.94),('UNIVERSITY',3.04),('OF',3.38),('OKLAHOMA.',3.62)]),
 mis1=('D',58.50,62.64,.0,.05,0,[('HE',.02),('CALLED',.28),('ME',.58),('ON',.76),('THE',.92),('PHONE,',1.06),('AND',1.96),('HE',2.10),('SAID,',2.22),("I'VE",2.56),('MADE',2.70),('A',2.88),('TERRIBLE',3.10),('MISTAKE.',3.56)]),
 mis2=('D',64.38,68.32,.0,.15,0,[('I',.02),('DO',.34),('NOT',.66),('WANT',1.04),('TO',1.52),('GO',2.40),('TO',2.82),('OKLAHOMA.',3.40)]))
FL=dict(A='1745091231531585555',C='1436366284837556224',S='950429545664000001',P='1887518650497745178',D='1889826581037588886',G='../../two/x/1934742168943644854')
B={k:(FL[v[0]],)+v[1:] for k,v in B.items()}
PL=dict(l=[('START','',0,[('feet',.10)],.02),('N1','guess.',0,[('spun',3.05)],.04),('71','yards.',0,[('dead',.0)],.04),('71','out.',0,[('wins',.0)],.02),('75','weeks.',0,[],1.05),('60','Catch.',0,[('back',.02)],.04),('65','another.',0,[],1.25),('56','wrong.',0,[],1.05),
 ('41','Lattimore.',0,[('foot',.10)],.10),('42','again.',0,[('mom',.12)],.16),('44','at.',0,[('gat1',.06),('gat2',.02)],.04),('45','ends.',0,[],.9),('31','title.',0,[('pick',.0)],.02),('31','hands.',0,[('play',.0)],.04),('37','subscribe.',0,[],1.2),
 ('20','touchdowns.',0,[('soon',.04)],.04),('22','Oklahoma.',0,[('mis1',.06),('mis2',.05)],.10),('26','first.',0,[],.55)])
def clean(k):   # one bite as 48k mono: rumble out, hiss down, evened out, set to the same loudness as the narration
    f,a,b,l,tl,nr,_=B[k]; fl='highpass=f=110,highpass=f=90'+(f',afftdn=nr={nr}:nf=-32:tn=1' if nr else '')+',acompressor=threshold=-26dB:ratio=3:attack=4:release=90,equalizer=f=2800:t=q:w=1.1:g=2.5,equalizer=f=350:t=q:w=1:g=-1.5,lowpass=f=10500'
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a-1.)),'-t',str(b-a+2.),'-i',X+f+'.mp4','-vn','-ac','1','-ar',str(SR),'-af',fl,'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); o=a-max(0,a-1.)
    i0,i1=int((o-l)*SR),int((o+b-a+tl)*SR); y=x[i0:i1].copy(); c=x[int(o*SR):int((o+b-a)*SR)]; e=np.sqrt(np.convolve(c**2,np.ones(1200)/1200,'same')); act=e>np.percentile(e,90)*.35; y*=.125/np.sqrt((c[act]**2).mean())
    g=np.ones(len(y)); L=int(l*SR); T=int(tl*SR)
    if L: g[:L]=np.linspace(0,.55,L)**1.5; r=int(.05*SR); g[L:L+r]=np.linspace(g[L-1],1,r)
    else: r=int(.012*SR); g[:r]=np.linspace(0,1,r)
    if T: g[-T:]=np.linspace(1,0,T)**1.5
    else: r=int(.03*SR); g[-r:]=np.linspace(1,0,r)
    return np.clip(y*g,-.95,.95).astype(np.float32),l
def main(v):
    sr,x=wf.read(f'base/voice_{v}.wav'); W=json.load(open(f'base/words_{v}.json')); x0=x; C=[]   # cuts: (time in the old track, seconds added)
    O=[]; add=0.
    for p,wd,n,L,post in PL[v]:
        if p=='START': nx=W[0][1]; gap=nx; P=0.; t=0.   # a cold open: the real voice comes before the first word
        else: I=[i for i,q in enumerate(W) if q[3]+str(q[4])==p and q[0]==wd][n]; end=W[I][2]; nx=W[I+1][1]; gap=nx-end; P=end+min(.16,gap*.45); t=P+add+.02
        for k,pre in L:
            t+=pre; f,a,b,*_=B[k]; O.append(dict(k=k,t=round(t,3),d=round(b-a,3),a=a,f=f,words=[[w_,round(t+q,3)] for w_,q in B[k][6]])); t+=b-a
        rest=nx-P; D=round(max(0.,t+.26+post-(P+add)-rest),3); C.append((P,D)); add+=D; print(p,wd,'gap',round(gap,2),'adds',D)
    N=[]
    for q in W: N.append([q[0],round(q[1]+sum(d for P,d in C if q[1]>=P),3),round(q[2]+sum(d for P,d in C if q[1]>=P),3),*q[3:]])
    out=[]; last=0
    for P,D in C: i=int(P*sr); out+= [x[last:i],np.zeros((int(D*sr),)+x.shape[1:],x.dtype)]; last=i
    out.append(x[last:]); y=np.concatenate(out); wf.write(f'voice_{v}.wav',sr,y); json.dump(N,open(f'words_{v}.json','w')); os.makedirs('bt',exist_ok=True)
    for b in O: z,l=clean(b['k']); wf.write(f"bt/{b['k']}.wav",SR,z); b['lead']=l
    json.dump(O,open(f'bites_{v}.json','w'),indent=0); print(v,'was',round(len(x0)/sr,2),'now',round(len(y)/sr,2)); [print(' ',b['k'],b['t'],b['d']) for b in O]
if __name__=='__main__': main(sys.argv[1])
