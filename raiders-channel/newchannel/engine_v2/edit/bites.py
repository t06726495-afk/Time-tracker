# bites.py v : drops short real sound bites (coaches, announcers) into the gaps between Liam's sentences.
# It never touches his voice: it only opens a gap, moves everything after it, and writes voice_v.wav, words_v.json and bites_v.json
import sys,json,subprocess,os,numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt
SR=48000; X='WORK/two/x/'
# key: file, start, end, lead-in room sound, tail room sound, noise cut (dB), [(word, seconds after the start)]
B=dict(
 first=('2047469094149193858',.22,1.48,.0,.10,5,[('WITH',.04),('THE',.22),('FIRST',.48),('PICK',.84)]),
 fisher=('2068423641247916406',12.36,14.44,.30,.35,8,[('BECAUSE',.05),("I'M",.45),('NO',.81),('LONGER',.95),('YOUR',1.21),('HEAD',1.41),('COACH.',1.57)]),
 romo=('1862240877206233452',37.20,38.84,.35,.10,6,[('I',.05),("CAN'T",.19),('BELIEVE',.39),('THEY',.53),("DIDN'T",.69),('TAKE',.87),('A',.99),('TIMEOUT!',1.12)]),
 eber=('1862253666578661850',4.30,5.94,.0,.10,0,[('YEAH,',.05),('I',.40),('LIKE',.70),('WHAT',1.05),('WE',1.18),('DID.',1.34)]),
 staf=('1747284718733733909',9.34,11.00,.0,.0,5,[('YEAH,',.05),('I',.28),('APPRECIATE',.36),('YOU,',.57),('BROTHER.',.76),('I',1.06),('HAVE',1.11),('SO',1.17),('MUCH',1.24),('RESPECT',1.31),('FOR',1.48),('YOU.',1.55)]),
 cold=('1469141184173916162',9.55,11.10,.0,.25,5,[('OH,',.04),('HE',.22),('FAKED',.37),('THE',.72),('SLIDE!',.92)]),
 goodness=('1469141184173916162',23.66,26.36,.0,.20,5,[('OH',.04),('MY',.62),('GOODNESS,',1.04),('DID',1.52),('YOU',1.76),('SEE',2.08),('THAT?',2.40)]),
 fooled=('1995737134804734175',16.16,17.52,.25,.0,5,[('I',.05),('WAS',.27),('TOTALLY',.47),('FOOLED.',.90)]),
 conf=('1845320775525429709',88.76,91.02,.0,.20,10,[('THEY',.05),('HAD',.15),('CONFUSION',.35),('AND',1.07),('TOO',1.12),('MANY',1.21),('GUYS',1.37),('ON',1.63),('THE',1.77),('FIELD.',1.87)]),
 result=('1846009493475545275',34.60,36.90,.0,.25,0,[('SO,',.04),('YOU',1.03),('CAN',1.20),('SEE',1.43),('THE',1.60),('RESULT.',1.75)]),
 purpose=('1846614667902193934',43.38,45.06,.0,.10,0,[('AND',.07),('WAS',.25),('IT',.80),('ON',.98),('PURPOSE?',1.15)]),
 dance=('1846614667902193934',52.06,54.19,.0,.0,0,[('BUT',.02),('I',.13),('GOT',.25),('MY',.35),('DANCING',.51),('SHOES',.81),('ON',1.20),('THIS',1.37),('MORNING,',1.56),('DAN.',1.84)]),
 maj=('2131731761742725162',65.90,69.28,.0,.06,4,[('AND',.04),('LIKE',.20),('A',.42),('KID,',.57),('I',.95),('SAID,',1.08),('HOORAY!',1.36),('WE',2.12),('GOT',2.25),('A',2.49),('TAILBACK!',2.70)]),
 orl=('1058892197393661952',7.50,9.28,.0,.18,6,[('POOR',.03),('GUY,',.24),('I',.52),("DON'T",.60),('EVEN',.70),('KNOW',.83),('IF',1.00),('HE',1.12),('REALIZED',1.26),('IT.',1.60)]),
 sat=('1836037801239785868',8.10,10.72,.0,.0,0,[('THE',.04),('MIDDLE',.13),('OF',.33),('THAT',.49),('OFFENSIVE',.63),('LINE',.95),('IS',1.16),('GETTING',1.33),('BLOWN',1.62),('UP.',1.90),('ATROCIOUS.',2.33)]),
 bo=('1053285812899581952',7.55,8.87,.25,.30,7,[("THEY'LL",.10),('NEVER',.42),('GET',.62),('HIM!',.90)]),
 eli=('1886441053869236704',32.38,34.46,.0,.0,4,[('ELI,',.04),('MAN,',.35),('I',.73),("DON'T",.80),('KNOW',.93),('HOW',1.03),('HE',1.17),('GOT',1.29),('OUT',1.47),('OF',1.72),('THERE!',1.81)]))
# where they go: after this word of this passage (word, occurrence), the bites in order with the pause before each, and a little extra pause after them
PL=dict(
 o=[('START','',0,[('cold',.10)],-.04),('a2','touchdown.',0,[('goodness',.0)],.02),('f2','Dorsett.',0,[('maj',.0)],.05),('g3','Touchdown.',0,[('fooled',.0)],.04),('i2','yards.',0,[('conf',.0)],.05),('i5','on.',0,[('result',.0)],.02),('i5','it.',0,[('purpose',.0),('dance',.10)],.04)],
 n=[('START','',0,[('first',.10)],.08),('b0','awful.',0,[('orl',.0)],.04),('b3','ever.',0,[('sat',.0)],.05),('c1','December.',0,[('fisher',.0)],.04),('c3','12.',0,[('romo',.0),('eber',.22)],.42),('f2','Tampa.',0,[('bo',.0)],.05),('f3','Giant.',0,[('eli',.0)],.05),('h5','it.',0,[('staf',.0)],.04)])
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
