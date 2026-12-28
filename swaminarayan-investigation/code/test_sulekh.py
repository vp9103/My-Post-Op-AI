"""Character error rate of sulekh.decode against aligned Unicode lines. usage: test_sulekh.py PAIRS.json"""
import sys,json,re,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from rapidfuzz.distance import Levenshtein as L
from sulekh import decode
norm=lambda s: re.sub(r'[^\u0a80-\u0aff]','',s).replace('ઇ','ઈ').replace('૦','')
P=json.load(open(sys.argv[1])); e=n=0; ops=Counter(); ex={}
for a,b,s in P:
    x,y=norm(decode(re.sub(r'[\d.]+','',a))),norm(re.sub(r'[૦-૯]','',b)); d=L.distance(x,y); e+=d; n+=len(y)
    for o in L.opcodes(x,y):
        if o.tag!='equal':
            k=(x[o.src_start:o.src_end],y[o.dest_start:o.dest_end]); ops[k]+=1; ex.setdefault(k,(a,b))
print('lines',len(P),'chars',n,'CER %.4f'%(e/n))
for k,c in ops.most_common(45): print(c,k,ex[k])
