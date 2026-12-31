import re,sys,html
def cues(f):
    out=[];last=''
    for b in open(f,encoding='utf8').read().split('\n\n'):
        m=re.search(r'(\d+):(\d+):(\d+)\.\d+ -->',b)
        if not m: continue
        t=int(m[1])*3600+int(m[2])*60+int(m[3])
        for l in b.split('\n')[1:]:
            if '-->' in l: continue
            l=html.unescape(re.sub('<[^>]+>','',l)).strip()
            if l and l!=last: out.append((t,l)); last=l
    return out
if __name__=="__main__":
  for f in sys.argv[1:]:
      c=cues(f); w=sum(len(l.split()) for _,l in c); print(f,'words',w,'end',c[-1][0],'wpm',round(w/c[-1][0]*60))
      cur=-1
      for t,l in c:
          if t//30!=cur: cur=t//30; print(f'\n[{t//60}:{t%60:02d}]',end=' ')
          print(l,end=' ')
      print()

