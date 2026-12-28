import csv,pickle,collections
S,PM=pickle.load(open('groups.pkl','rb')); X=pickle.load(open('cross.pkl','rb'))
J={int(r['n']):r['judgement'] for r in csv.DictReader(open('batches/cross.csv'))}
over={27,80,364,376,400,529}  # coordinator overruled S -> N after reading both summaries
rows=[]
for D,j in((PM,'P'),(S,'S')):
    G=collections.defaultdict(list)
    for k in sorted(D): G[D[k]].append(k)
    for g in G.values():
        for a,b in zip(g,g[1:]):
            if j=='S' and PM[a]==PM[b]: continue
            rows.append(('AT.'+a,'AT.'+b,j,'within-batch grouping'))
for n,(a,b) in enumerate(X):
    if J[n]!='N': rows.append(('AT.'+a,'AT.'+b,'N' if n in over else J[n],'cross-group check'+('; coordinator overruled to N' if n in over else '')))
    else: rows.append(('AT.'+a,'AT.'+b,'N','cross-group check'))
w=csv.writer(open('/home/user/My-Post-Op-AI/swaminarayan-investigation/05_analysis/dedupe/pair_judgements.csv','w',newline=''),lineterminator='\n'); w.writerow(['a','b','judgement','source']); w.writerows(rows); print(collections.Counter(r[2] for r in rows))
