# script_check.py SCRIPT.md [...]: reads only the spoken lines and flags the things that make a script sound generic.
# The ranges come from eight transcripts of videos the user sent or we found. They are a guide, not a law: two good documentaries fail the personality line.
import re,sys,statistics as st
WPM=155
ME=re.compile(r"\b(i|i'm|i've|i'd|i'll|my|me)\b",re.I); YOU=re.compile(r"\b(you|your|you're|you've|you'd|you'll)\b",re.I)
STOCK=['little did','but that\'s not all','in the world of','changed everything','the rest is history','let that sink in','buckle up','game-changer','a testament to','what happened next','shocked the world','only time will tell','isn\'t just','it\'s not just','against all odds','fast forward','nobody saw it coming']
def spoken(t):
    return [l.strip() for l in t.split('\n') if l.strip() and not re.match(r'\s*(\[|#|Cover|Title|\||-|>|\*\*)',l)]
def check(f):
    L=spoken(open(f,encoding='utf8').read()); T=' '.join(L).replace('\u2019',"'"); W=T.split(); w=len(W)
    S=[x for x in re.split(r'(?<=[.?!])\s+',T) if x.strip()]; n=[len(x.split()) for x in S]; out=[]
    def row(name,val,ok,why): out.append((('ok  ' if ok else 'LOOK'),name,val,why))
    row('length',f'{w} words, about {w/WPM:.1f} min',1700<=w<=2300,'12 to 14 minutes until the channel is verified')
    p=(len(ME.findall(T))+len(YOU.findall(T)))/w*100; row('personality',f'{p:.1f} I/you words per 100',p>=2,'BlitzTalk 3.2, ours 0.9 to 1.7')
    q=T.count('?'); row('questions',q,q/w*1000>=3,'about one every 300 words; BlitzTalk has 23')
    s=sum(x<6 for x in n)/len(n); row('short lines',f'{s:.0%} under 6 words, middle {st.median(n):g}',s>=.15 and max(n)<45,'mix short hits with longer lines')
    first=' '.join(W[:80]); row('opening',first[:150]+'...','?' in first or bool(re.search(r'\b(but|except|until|never|banned|nobody|no one|why|how|which)\b',first,re.I)),'the first 30 seconds must leave a question open')
    sub=[round(len(' '.join(L[:i+1]).split())/w*100) for i,l in enumerate(L) if re.search(r'subscrib',l,re.I)]; row('like and subscribe',f'at {sub} percent',any(55<=x<=78 for x in sub) and any(x>=95 for x in sub),'once at 60 to 75 percent and once at the end')
    row('ending',S[-3][:110],'?' in ' '.join(S[-7:]),'end on something people can argue about')
    b=[x for x in STOCK if x in T.lower()]; row('stock phrases',b or 'none',not b,'these sound like every other AI script')
    o=[' '.join(x.lower().split()[:2]) for x in S]; r={k:o.count(k) for k in set(o) if o.count(k)>=6}; row('repeated starts',r or 'none',not r,'same two words opening 6 or more sentences')
    print('\n'+f); [print(f'  {a} {b}: {c}   ({d})') for a,b,c,d in out]; print('  A person still has to check: one real opinion per part, one odd true detail per part, no two parts built the same way, every fact sourced.')
if __name__=='__main__': [check(f) for f in sys.argv[1:]]
