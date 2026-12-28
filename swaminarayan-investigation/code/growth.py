"""Do stories grow? Coarse check on the five-step class (A0-A4), events told by works whose earliest possible dates lie more than five years apart.
The answer depends on what is compared, so all three ways are reported. 'Strongest of all later versions' has more chances to be stronger than one early version: it is biased upwards."""
import csv,collections,os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WC={r['code']:r for r in csv.DictReader(open(P+'/03_database/src/work_codes.csv',encoding='utf8'))}
def run():
    g=collections.defaultdict(lambda:collections.defaultdict(int))
    for a in csv.DictReader(open(P+'/03_database/csv/attestations.csv',encoding='utf8')): g[a['event_id']][a['work']]=max(g[a['event_id']][a['work']],int(a['anomaly_class'][1]))
    y=lambda w:int(WC[w]['ce_from']);out={'earliest vs latest version':collections.Counter(),'earliest vs strongest later version':collections.Counter(),'earliest vs each later version':collections.Counter()}
    s=lambda a,b:'up' if b>a else 'down' if b<a else 'same'
    for e,q in g.items():
        W=sorted(q,key=y);lo,hi=y(W[0]),y(W[-1])
        if hi-lo<=5: continue
        f=max(q[w] for w in W if y(w)==lo);L=[w for w in W if y(w)>lo+5]
        out['earliest vs latest version'][s(f,max(q[w] for w in W if y(w)==hi))]+=1
        out['earliest vs strongest later version'][s(f,max(q[w] for w in L))]+=1
        for w in L: out['earliest vs each later version'][s(f,q[w])]+=1
    return out
if __name__=='__main__':
    o=csv.writer(open(P+'/05_analysis/cumulative/growth.csv','w',newline=''),lineterminator='\n');o.writerow(['comparison','up','down','same'])
    for k,c in run().items(): o.writerow([k,c['up'],c['down'],c['same']]);print(k,dict(c))
