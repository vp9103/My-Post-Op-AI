"""Shared runs of words between two Gujarati prose works, with a control.
usage: python3 -I shared_wording.py DIR_A DIR_B [N] [FIRST LAST]   (FIRST LAST: use only these pages of A, to leave out the publisher's own pages)
Counts distinct runs of N words (default 6) of A that also stand in B, ignoring punctuation, vowel-length and nasal signs.
Control: the same count for A with the words of every sentence put in reverse order. Prints the longest shared stretches with places."""
import sys,re,glob,os,unicodedata
def words(d):
    W=[]
    for f in sorted(glob.glob(d+'/*.txt')):
        pg=''
        for l in open(f,encoding='utf8'):
            m=re.match(r'=== (p\.?\S+)',l)
            if m: pg=m.group(1); continue
            for w in re.findall('[\u0a80-\u0ae5\u0af0-\u0aff]+',unicodedata.normalize('NFC',l)):
                k=w.replace('ી','િ').replace('ૂ','ુ').replace('ં','').replace('ઁ','').replace('શ','સ').replace('ળ','લ')
                if k: W.append((k,pg,w))
    return W
a,b=words(sys.argv[1]),words(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 6
if len(sys.argv)>5: a=[x for x in a if int(sys.argv[4])<=int(re.sub('[^0-9]','',x[1]) or 0)<=int(sys.argv[5])]
B={}
for i in range(len(b)-N+1): B.setdefault(tuple(x[0] for x in b[i:i+N]),i)
A={tuple(x[0] for x in a[i:i+N]) for i in range(len(a)-N+1)}; R={tuple(reversed(k)) for k in A}
print(os.path.basename(sys.argv[1]),len(a),'words;',os.path.basename(sys.argv[2]),len(b),'words; runs of',N,'shared',len(A&set(B)),'control',len(R&set(B)))
i=0; out=[]
while i<len(a)-N+1:
    k=tuple(x[0] for x in a[i:i+N])
    if k in B:
        j=B[k]; n=N
        while i+n<len(a) and j+n<len(b) and a[i+n][0]==b[j+n][0]: n+=1
        out.append((n,a[i][1],b[j][1],' '.join(x[2] for x in a[i:i+n]))); i+=n
    else: i+=1
for o in sorted(out,reverse=True)[:25]: print(*o)
