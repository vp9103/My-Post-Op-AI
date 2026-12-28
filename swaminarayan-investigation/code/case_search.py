"""case_search.py CASES.json OUT.csv BOOKDIR [BOOKDIR...]
Proximity keyword search for the priority cases over page/chunk text files (folder = one book). Each case is
{"id":..,"all":[regex,regex..],"window":300}; every regex must match inside one window. Text and patterns are normalised
(long/short i,u merged; anusvara dropped) so spelling variants are found. Coverage of this search is KW, never READ."""
import sys,json,re,glob,os,csv,unicodedata
from multiprocessing import Pool
def norm(s):
    s=unicodedata.normalize('NFC',s); s=s.replace('\u0ac0','\u0abf').replace('\u0ac2','\u0ac1').replace('\u0a82','').replace('ઈ','ઇ').replace('ઊ','ઉ')
    return re.sub(r'\s+',' ',s)
cases=json.load(open(sys.argv[1],encoding='utf8'))
for c in cases: c['rx']=[re.compile(norm(x)) for x in c['all']]
def book(d):
    parts=[]
    for f in sorted(glob.glob(d+'/**/*.txt',recursive=True)):
        t=open(f,encoding='utf8').read()
        if '=== p.' in t: parts+=[(m[1],norm(m[2])) for m in re.finditer(r'=== (p\.\d+) ===\n(.*?)(?==== p\.|\Z)',t,re.S)]
        else: parts.append((os.path.basename(f)[:-4],norm(t)))
    txt='';off=[]
    for loc,t in parts: off.append((len(txt),loc)); txt+=t+' '
    out=[]
    import bisect
    st=[o for o,_ in off]
    for c in cases:
        last=-10**9; w=c.get('window',300); rs=c['rx']
        for m in rs[0].finditer(txt):
            if m.start()-last<c.get('gap',1500): continue
            a=max(0,m.start()-w); seg=txt[a:m.start()+w]
            if all(r.search(seg) for r in rs[1:]):
                last=m.start(); loc=off[bisect.bisect_right(st,m.start())-1][1]
                out.append((c['id'],os.path.basename(d.rstrip('/')),loc,txt[max(0,m.start()-90):m.start()+150]))
    return out,(os.path.basename(d.rstrip('/')),len(parts),len(txt))
if __name__=='__main__':
    with Pool(3) as p: R=p.map(book,sys.argv[3:],chunksize=1)
    with open(sys.argv[2],'w',newline='',encoding='utf8') as g:
        w=csv.writer(g); w.writerow(['case','book','loc','context']); [w.writerow(r) for x,_ in R for r in x]
    import collections
    C=collections.Counter((r[0],r[1]) for x,_ in R for r in x)
    for c in cases: print(c['id'],{b:n for (i,b),n in sorted(C.items()) if i==c['id']})
    print('searched',[x for _,x in R])
