"""text_reuse.py CONFIG.json OUT_PREFIX
Finds shared wording between works. CONFIG maps work code -> glob of text files.
Normalisation: Gujarati letters only; long/short i and u merged; anusvara, digits, punctuation and refrain tokens dropped.
A shared run = maximal chain of consecutive 5-word shingles that occur in both works and in at most MAXW works.
Writes OUT_PREFIX_pairs.csv (totals) and OUT_PREFIX_runs.csv (runs of >= MINRUN words, no text beyond 12 words)."""
import sys,json,re,glob,csv,collections,os
N=5; MAXW=4; MINRUN=8
MAP=str.maketrans({'ી':'િ','ઈ':'ઇ','ૂ':'ુ','ઊ':'ઉ','શ':'સ','ષ':'સ','ં':None,'ઁ':None,'઼':None,'ઃ':None})
def toks(t):
    t=re.sub(r'=== p\.\d+ ===',lambda m:' PAGE'+m.group(0)[6:10]+' ',t)
    t=re.sub(r"અચ૦"," ",t)
    out=[];page=''
    for w in re.findall(r"PAGE\d{4}|[\u0a80-\u0aff']+",t):
        if w.startswith('PAGE'): page=w[4:]; continue
        w=re.sub(r"[૦-૯0-9']","",w).translate(MAP)
        if len(w)>0: out.append((w,page))
    return out
def main():
    cfg=json.load(open(sys.argv[1])); pre=sys.argv[2]
    T={}
    for k,g in cfg.items():
        L=[]
        for f in sorted(sum([glob.glob(x) for x in (g if isinstance(g,list) else [g])],[])):
            b=os.path.basename(f)
            L+=[(w,(b if not pg else pg)) for w,pg in toks(open(f,encoding='utf8').read())]
        T[k]=L; print(k,len(L),flush=True)
    idx=collections.defaultdict(dict)
    for k,L in T.items():
        for i in range(len(L)-N+1):
            h=hash(tuple(x[0] for x in L[i:i+N])); d=idx[h]
            if k not in d: d[k]=[i]
            elif len(d[k])<20: d[k].append(i)
    keep={h:d for h,d in idx.items() if 2<=len(d)<=MAXW}; del idx
    print('shared shingles',len(keep),flush=True)
    pairs=collections.defaultdict(list)
    for h,d in keep.items():
        ks=sorted(d)
        for a in range(len(ks)):
            for b in range(a+1,len(ks)):
                for i in d[ks[a]]:
                    for j in d[ks[b]]: pairs[(ks[a],ks[b])].append((i,j))
    W=csv.writer(open(pre+'_pairs.csv','w',encoding='utf8')); W.writerow(['work_a','work_b','words_a','words_b','runs','words_in_runs_a','share_a_pct','longest_run'])
    R=csv.writer(open(pre+'_runs.csv','w',encoding='utf8')); R.writerow(['work_a','loc_a','work_b','loc_b','words','opening_words'])
    for (a,b),L in sorted(pairs.items()):
        s=set(L); runs=[]
        for i,j in L:
            if (i-1,j-1) in s: continue
            n=0
            while (i+n,j+n) in s: n+=1
            if n+N-1>=MINRUN: runs.append((n+N-1,i,j))
        cov=set()
        for n,i,j in runs: cov.update(range(i,i+n))
        W.writerow([a,b,len(T[a]),len(T[b]),len(runs),len(cov),round(100*len(cov)/max(1,len(T[a])),2),max([r[0] for r in runs],default=0)])
        seen=set()
        for n,i,j in sorted(runs,key=lambda r:r[1]):
            if i in seen: continue
            seen.add(i); R.writerow([a,T[a][i][1],b,T[b][j][1],n,' '.join(x[0] for x in T[a][i:i+12])])
main()
