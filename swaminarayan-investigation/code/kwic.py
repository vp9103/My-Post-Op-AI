"""kwic.py REGEX GLOB [WIDTH] [MAX]  - keyword in context over chunk files; prints file page and context."""
import re,sys,glob,os
rx=re.compile(sys.argv[1]); W=int(sys.argv[3]) if len(sys.argv)>3 else 200; M=int(sys.argv[4]) if len(sys.argv)>4 else 60
n=0; tot={}
for f in sorted(glob.glob(sys.argv[2])):
    t=open(f,encoding='utf8').read(); page='?'; b=os.path.basename(os.path.dirname(f)); last=-10**9
    marks=[(m.start(),m.group(1)) for m in re.finditer(r'=== p\.(\d+) ===',t)]
    for m in rx.finditer(t):
        tot[b]=tot.get(b,0)+1
        if m.start()-last<W: continue
        last=m.start(); pg=[p for s,p in marks if s<=m.start()][-1:] or ['?']
        if n<M: print(f'[{b} p.{pg[0]}]',re.sub(r'\s+',' ',t[max(0,m.start()-W):m.end()+W])); print()
        n+=1
print('TOTAL',tot,'shown',min(n,M),'of',n)
