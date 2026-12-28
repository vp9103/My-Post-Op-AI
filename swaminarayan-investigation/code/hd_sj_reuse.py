"""Shared lines between the Sanskrit of the Haridigvijay (machine text of the scanned print, noisy) and the Satsangijivan (web text).
usage: hd_sj_reuse.py HD_OCR_DIR[,HD_OCR_DIR2] SJ_TEXT_DIR OUT.csv
Pages are files named <page>.san.txt or <page>.txt. With two directories (two machine readings) the better score of the two counts, for text and control alike.
Each SJ half-verse is reduced to its consonants and looked up in the consonant stream of each HD page (plus the head of the next).
Score = share of the half-verse's consonants found in order in the best window (rapidfuzz partial_ratio, 0-100).
Control: the same half-verses with their words in reverse order.
Writes one row for every half-verse with score >= 80, and prints counts for text and control at several cut-offs."""
import sys,os,re,glob,csv,collections
from concurrent.futures import ProcessPoolExecutor
from rapidfuzz import fuzz
VOW=re.compile('[\u0900-\u0903\u0904-\u0914\u093a-\u0950\u0951-\u0957\u0962-\u0963\u0966-\u097f]')
def sk(s):
    s=re.sub('[^\u0900-\u097f]','',s); s=re.sub('[०-९।॥ऽ]','',s); s=VOW.sub('',s)
    return s.replace('ळ','ल').replace('व','ब').replace('ष','श').replace('ण','न').replace('ङ','न').replace('ञ','न').replace('म','न')
hd,sjd,out=sys.argv[1:4]
K=6; buf={}; idx=collections.defaultdict(set)
for n,d in enumerate(hd.split(',')):
    pages={int(os.path.basename(f).split('.')[0]):sk(open(f,encoding='utf8').read()) for f in glob.glob(d+'/*.txt') if re.fullmatch(r'\d+(\.san)?\.txt',os.path.basename(f))}
    for p in pages: buf[p,n]=pages[p]+pages.get(p+1,'')[:60]
P=sorted(buf)
for p in P:
    t=buf[p]
    for i in range(len(t)-K+1): idx[t[i:i+K]].add(p)
def best(s):
    c=collections.Counter()
    for i in range(len(s)-K+1):
        for p in idx.get(s[i:i+K],()): c[p]+=1
    b=(0,None)
    for p,n in c.most_common(6):
        r=fuzz.partial_ratio(s,buf[p])
        if r>b[0]: b=(r,p[0])
    return b
def job(f):
    R=[]
    name=os.path.basename(f)[:-4]
    v=0
    for l in open(f,encoding='utf8'):
        if not l.startswith('SA:'): continue
        v+=1
        for h,part in enumerate(l[3:].split('/')):
            s=sk(part)
            if len(s)<14: continue
            w=[sk(x) for x in part.split()]; rev=''.join(reversed(w))
            a=best(s); c=best(rev)
            R.append((name,v,'ab'[h] if h<2 else 'c',len(s),round(a[0]),a[1],round(c[0]),part.strip()))
    return R
if __name__=='__main__':
    files=sorted(glob.glob(sjd+'/sj_*.txt'),key=lambda f:[int(x) for x in re.findall(r'\d+',os.path.basename(f))])
    with ProcessPoolExecutor(4) as ex: R=[r for x in ex.map(job,files,chunksize=8) for r in x]
    print('half-verses compared',len(R),'HD pages',len({p[0] for p in P}),'readings',len(P))
    for c in (70,75,80,85,90,95): print('score >=',c,'text',sum(r[4]>=c for r in R),'control',sum(r[6]>=c for r in R))
    with open(out,'w',encoding='utf8',newline='') as fo:
        w=csv.writer(fo); w.writerow('sj_chapter,line,half,consonants,score,hd_scan_page,control_score'.split(','))
        for r in R:
            if r[4]>=80: w.writerow(r[:7])
    by=collections.Counter(r[0] for r in R if r[4]>=85); tot=collections.Counter(r[0] for r in R)
    for k,n in by.most_common(45): print(k,n,'of',tot[k],'HD pages',collections.Counter(r[5] for r in R if r[0]==k and r[4]>=85).most_common(6))
