"""How much of one printing of a book stands in another, page by page, by runs of 14 consonants (spacing and vowel signs ignored).
usage: python3 -I compare_printings.py TEXT_ROOT BOOK_A BOOK_B   (folders of page texts made by chunk_book.py)"""
import sys
import re,glob,unicodedata,collections
C=sys.argv[1].rstrip('/')+'/'
def chars(d):  # damaged spacing: compare consonants only, spaces ignored
    P={}
    for f in sorted(glob.glob(C+d+'/*.txt')):
        for m in re.finditer(r'=== p\.?(\d+) ===\n(.*?)(?=\n=== p|\Z)',open(f,encoding='utf8').read(),re.S):
            P[int(m[1])]=''.join(re.findall('[\u0a95-\u0ab9]',unicodedata.normalize('NFC',m[2]))).replace('શ','સ').replace('ળ','લ')
    return P
K=chars(sys.argv[2]); L=chars(sys.argv[3]); N=14
S=collections.defaultdict(list)
for p,t in L.items():
    t2=t+L.get(p+1,'')[:N]
    for i in range(len(t2)-N+1): S[t2[i:i+N]].append(p)
R=[]
for p in sorted(K):
    t=K[p]; n=len(t)
    if n<150: R.append((p,n,None,None)); continue
    cov=[0]*n; hit=collections.Counter()
    for i in range(n-N+1):
        q=S.get(t[i:i+N])
        if q:
            for j in range(i,i+N): cov[j]=1
            hit[q[0]]+=1
    R.append((p,n,sum(cov)/n,hit.most_common(1)[0][0] if hit else None))
ok=[r for r in R if r[2] is not None]
print('pages',len(R),'with text',len(ok),'share of letters in shared runs',round(sum(r[1]*r[2] for r in ok)/sum(r[1] for r in ok),2))
b=collections.Counter(min(9,int(r[2]*10)) for r in ok); print('pages by share, tenths',sorted(b.items()))
run=[];prev=None
for r in ok:
    k='same' if r[2]>=.35 else 'mixed' if r[2]>=.1 else 'other'
    if prev and prev[0]==k: prev[2]=r[0]; prev[3]+=1
    else: prev=[k,r[0],r[0],1]; run.append(prev)
print([x for x in run if x[3]>=4])
