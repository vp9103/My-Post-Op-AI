"""What a later book added when it copied an earlier one.
usage: python3 -I copy_additions.py EARLIER_DIR LATER_DIR FIRST LAST OUT.csv
Finds shared runs of 5+ words, chains neighbouring runs (same order, near each other in both books), and writes the stretch between two
neighbouring runs whenever the later book is longer there by 8 words or more ('added') or the earlier one is ('left out')."""
import sys,re,glob,unicodedata,csv,collections
def words(d):
    W=[]
    for f in sorted(glob.glob(d+'/*.txt')):
        pg=0
        for l in open(f,encoding='utf8'):
            m=re.match(r'=== p\.?(\d+)',l)
            if m: pg=int(m.group(1)); continue
            for w in re.findall('[\u0a80-\u0ae5\u0af0-\u0aff]+',unicodedata.normalize('NFC',l)):
                k=w.replace('ી','િ').replace('ૂ','ુ').replace('ં','').replace('ઁ','').replace('શ','સ').replace('ળ','લ')
                if k: W.append((k,pg,w))
    return W
a=[x for x in words(sys.argv[1]) if int(sys.argv[3])<=x[1]<=int(sys.argv[4])]; b=words(sys.argv[2]); N=5
B=collections.defaultdict(list)
for i in range(len(b)-N+1): B[tuple(x[0] for x in b[i:i+N])].append(i)
runs=[]; i=0; last=None
while i<len(a)-N+1:
    c=B.get(tuple(x[0] for x in a[i:i+N]),[])
    if not c: i+=1; continue
    j=min(c,key=lambda q:abs(q-last)) if last is not None else c[0]
    n=N
    while i+n<len(a) and j+n<len(b) and a[i+n][0]==b[j+n][0]: n+=1
    if len(c)==1 or (last is not None and abs(j-last)<400): runs.append((i,j,n)); last=j+n
    i+=n
R=[]; used=sum(n for _,_,n in runs); chained=0
for (i,j,n),(i2,j2,n2) in zip(runs,runs[1:]):
    ga,gb=i2-i-n,j2-j-n
    if 0<=gb<=220 and 0<=ga<=120:
        chained+=1; wa,wb=' '.join(x[2] for x in a[i+n:i2]),' '.join(x[2] for x in b[j+n:j2])
        if gb-ga>=8: R.append(('added',a[i+n-1][1],b[j+n-1][1],gb-ga,wa,wb))
        elif ga-gb>=8: R.append(('left out',a[i+n-1][1],b[j+n-1][1],ga-gb,wa,wb))
print('words of the earlier book used',len(a),'in shared runs',used,'runs',len(runs),'chained',chained,'added',sum(r[0]=='added' for r in R),'left out',sum(r[0]!='added' for r in R))
with open(sys.argv[5],'w',encoding='utf8',newline='') as f:
    w=csv.writer(f); w.writerow(['kind','earlier_page','later_page','words_more','earlier_text_between','later_text_between']); w.writerows(R)
