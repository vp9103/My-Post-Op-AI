"""Counts and sensitivity tables for the cumulative analysis. Reads 03_database/csv, writes 05_analysis/cumulative/*.csv and prints a summary.
No probabilities are multiplied anywhere: this only counts, removes groups of related evidence, and shows what is left."""
import csv,collections,os,json
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(P); os.makedirs('05_analysis/cumulative',exist_ok=True)
rd=lambda n:list(csv.DictReader(open(f'03_database/csv/{n}.csv',encoding='utf8')))
A=rd('attestations'); E=rd('events'); W={r['code']:r for r in csv.DictReader(open('03_database/src/work_codes.csv',encoding='utf8'))}
C=collections.Counter; g=collections.defaultdict(list); gp=collections.defaultdict(list)
for a in A: g[a['event_id']].append(a); gp[a['event_id_permissive']].append(a)
out=[]
def row(k,v,n=''): out.append((k,v,n))
row('attestations',len(A)); row('events, strict rule (lower bound)',len(g)); row('events, permissive rule (upper bound)',len(gp))
for nm,G in(('strict',g),('permissive',gp)):
    c=C(e['agent_group'] for e in E) if nm=='strict' else C(sorted(C(x['agent_group'] for x in v).items(),key=lambda q:(-q[1],q[0]))[0][0] for v in G.values())
    for k,n in c.most_common(): row(f'events by agent, {nm}: {k}',n)
row('events told by one work only',sum(int(e['n_works'])==1 for e in E)); row('events told by two or more works',sum(int(e['n_works'])>=2 for e in E)); row('events told by three or more works',sum(int(e['n_works'])>=3 for e in E))
for k,n in sorted(C(e['best_proximity'] for e in E).items()): row(f'events by best proximity {k}',n)
for k,n in sorted(C(e['class_earliest'] for e in E).items()): row(f'events by class in earliest work {k}',n)
row('events with an exact computed day',sum('day computed' in e['date_note'] for e in E)); row('events with a year',sum(bool(e['ce_from']) for e in E)); row('events with no year',sum(not e['ce_from'] for e in E))
row('named people in reports (distinct normalised)',len(rd('people'))); 
wt=rd('witnesses'); row('events with at least one named person in a witness role',len({w['event_id'] for w in wt if w['name_english'].strip()}))
# filters: what is left after each requirement
CO={'VA','SJ','BC','HS','HV','AC','PP'}   # finished by about 1831-48 by people who knew him
steps=[('all events',lambda e,v:True),('claimed anomaly public or physical (A3-A4) in some report',lambda e,v:any(x['anomaly_class'] in('A3','A4') for x in v)),
('and reported by someone who took part or saw it (P1-P2)',lambda e,v:any(x['anomaly_class'] in('A3','A4') and x['proximity'] in('P1','P2') for x in v)),
('and that report is A4 (would conflict with known limits if exactly as told)',lambda e,v:any(x['anomaly_class']=='A4' and x['proximity'] in('P1','P2') for x in v)),
('and in a work finished by people who knew him (VA SJ BC HS HV AC PP)',lambda e,v:any(x['anomaly_class']=='A4' and x['proximity'] in('P1','P2') and x['work'] in CO for x in v))]
S=[]
for n,f in steps:
    k=[e for e in g if f(e,g[e])]; S.append((n,len(k),' '.join(k) if len(k)<=20 else ''))
# concentration
wk=C(a['work'] for a in A); top=wk.most_common(3)
row('share of attestations in the three largest works',f"{sum(n for _,n in top)/len(A):.1%}",', '.join(k for k,_ in top))
KUN={'HCS','AV','BH','GP','GL','GV','HC','HK','LC','MJ','NG','PM','RJ','SK','VC'}
row('attestations read in editions of one modern publisher',sum(a['work'] in KUN for a in A)); row('events known only through that publisher\'s editions',sum(all(x['work'] in KUN for x in v) for v in g.values()))
row('events in at least one work finished by people who knew him, by about 1848',sum(any(x['work'] in CO for x in v) for v in g.values()))
row('events first appearing only in later works',sum(all(x['work'] not in CO for x in v) for v in g.values()))
sr=[]
for w in wk:
    left=sum(any(x['work']!=w for x in v) for v in g.values()); sr.append((w,W[w]['title'] if 'title' in W[w] else '',wk[w],len(g)-left,left))
w=csv.writer(open('05_analysis/cumulative/leave_one_work_out.csv','w',encoding='utf8',newline=''),lineterminator='\n'); w.writerow(['work','title','attestations','events lost without it','events left']); w.writerows(sorted(sr,key=lambda r:-r[3]))
w=csv.writer(open('05_analysis/cumulative/filters.csv','w',encoding='utf8',newline=''),lineterminator='\n'); w.writerow(['requirement','events left','event ids (if 20 or fewer)']); w.writerows(S)
w=csv.writer(open('05_analysis/cumulative/counts.csv','w',encoding='utf8',newline=''),lineterminator='\n'); w.writerow(['measure','value','note']); w.writerows(out)
if __name__=='__main__':
    for r in out: print(*r,sep=' | ')
    print(); [print(*s,sep=' | ') for s in S]; print(); [print(*s,sep=' | ') for s in sorted(sr,key=lambda r:-r[3])]
