"""Compare the web text of the Bhaktachintamani with the printing of 1924 (Devanagari type), couplet by couplet."""
# compare 1924 print (Devanagari OCR) with the web text (Gujarati script), couplet by couplet
import json,re,glob,sys,difflib
from rapidfuzz import fuzz
import os
S=os.environ['WORKDIR'].rstrip('/')+'/'   # needs work/bc_verses.json (web text) and raw/bc1924/ocr/N.txt (tesseract hin, 480 dpi)
V=json.load(open(S+'work/bc_verses.json',encoding='utf8'))
def norm(t,guj):
    if guj: t=''.join(chr(ord(c)-0x180) if 0x0A80<=ord(c)<=0x0AFF else c for c in t)
    t=re.sub(r'[^\u0904-\u0939]','',t)            # keep only letters: vowel signs vary most in OCR
    for a,b in(('ळ','ल'),('ष','श'),('ई','इ'),('ऊ','उ'),('ऐ','ए'),('औ','ओ'),('ण','न')): t=t.replace(a,b)
    return t
P=sorted(int(re.search(r'(\d+)\.txt',f).group(1)) for f in glob.glob(S+'raw/bc1924/ocr/*.txt'))
T='';M=[]
for p in P:
    x=norm(open(S+f'raw/bc1924/ocr/{p}.txt',encoding='utf8').read(),False); M.append((len(T),p)); T+=x
import bisect
def page(i): return M[bisect.bisect_right([m[0] for m in M],i)-1][1]
import bisect as _b
out=[]
keys=sorted(V,key=lambda k:tuple(map(int,k.split('.'))))
Q=[norm(V[k],True) for k in keys]; tot=sum(map(len,Q)); cum=0
def find(q,lo,hi):
    r=fuzz.partial_ratio_alignment(q,T[lo:hi]); return (r.score,lo+r.dest_start,lo+r.dest_end) if r else (0,0,0)
# anchor: every 40th couplet searched in the whole text
from concurrent.futures import ProcessPoolExecutor
def anc(i): return i,find(Q[i],0,len(T))
with ProcessPoolExecutor(4) as ex: AN=[(i,r) for i,r in ex.map(anc,range(0,len(keys),40)) if r[0]>=70]
# keep the longest increasing chain
import functools
L=[];
for i,r in AN:
    L.append((i,r[1]))
best=[1]*len(L);prev=[-1]*len(L)
for x in range(len(L)):
    for y in range(x):
        if L[y][1]<L[x][1] and best[y]+1>best[x]: best[x]=best[y]+1;prev[x]=y
x=max(range(len(L)),key=lambda j:best[j]);ch=[]
while x>=0: ch.append(L[x]);x=prev[x]
ch.reverse();print('anchors',len(AN),'chain',len(ch),ch[:2],ch[-2:])
xi=[c[0] for c in ch]
def win(i):
    j=_b.bisect_right(xi,i)-1
    lo=ch[j][1]-300 if j>=0 else max(0,ch[0][1]-(xi[0]-i)*60-3000)
    hi=ch[j+1][1]+400 if j+1<len(ch) else ch[-1][1]+(i-xi[-1])*60+3000
    return max(0,lo),min(len(T),hi)
for i,k in enumerate(keys):
    q=Q[i]
    s,a0,b0=find(q,*win(i)); out.append((k,len(q),round(s),page(a0) if s>=60 else None,a0,b0))
json.dump(out,open(S+'work/cmp1924.json','w'))
import collections
ok=[o for o in out if o[3]];print(len(out),'couplets;',len(ok),'found;',len(out)-len(ok),'not');print('last page',max(o[3] for o in ok),'last key',ok[-1][0])
b=[o for o in out if not o[3]];print(b[:60])

D=[list(o) for o in out]
Q={k:norm(V[k],True) for k in V}
res={}
for i,d in enumerate(D):
    k=d[0]
    if d[3]: res[k]=('found in place',d[2],d[3]);continue
    r=fuzz.partial_ratio_alignment(Q[k],T)
    if r.score>=60: res[k]=('found on another scanned page',round(r.score),page(r.dest_start));continue
    a=i-1
    while a>=0 and not D[a][3]: a-=1
    b=i+1
    while b<len(D) and not D[b][3]: b+=1
    need=sum(len(Q[D[x][0]]) for x in range(a+1,b)); have=(D[b][4]-D[a][5]) if a>=0 and b<len(D) else None
    res[k]=('badly read, space for it present' if have is not None and have>=0.6*need else 'CHECK',d[2],D[a][3],have,need,T[D[a][5]:D[b][4]][:120])
import collections; print(collections.Counter(v[0] for v in res.values()))
for k,v in res.items():
    if v[0]=='CHECK': print(k,v)
# text in the print with no couplet: inside chapters only, not noise
ex=[]
for a,b in zip(D,D[1:]):
    if a[3] and b[3] and a[0].split('.')[0]==b[0].split('.')[0]:
        t=T[a[5]:b[4]]
        if len(t)>32: ex.append((a[0],b[0],page(a[5]),len(t),t[:90]))
print(len(ex)); [print(e) for e in ex]
json.dump(res,open(S+'work/cmp1924_res.json','w'),ensure_ascii=False)
print('=====FILTERED')
for a,b,p,n,t in ex:
    t2=T[[d for d in D if d[0]==a][0][5]:[d for d in D if d[0]==b][0][4]]
    t3=re.sub('भ?क?तचत[मस]न|एपरभकत','',t2); z=sum(t3.count(c) for c in 'जकअऋफछलआउ')
    # longest stretch with little noise
    best=0
    for i in range(0,max(1,len(t3)-28)):
        w=t3[i:i+28]
        if len(w)==28 and sum(w.count(c) for c in 'जकअऋफछलआउ')<=11: best+=1
    if best>=6: print(a,b,p,n,best,t3[:130])
