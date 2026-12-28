#!/usr/bin/env python3
"""The man himself against the stories about him.

For every man who left a narrative book of his own: the episodes in which OTHER books name him as present
(witness, recipient, helper, opponent), and whether his own book has the same episode. Names are matched on the
people listed with each report; the roles are those the readers entered. Output: 05_analysis/own_voice/.
"""
import csv,re,collections,os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
rd=lambda f:list(csv.DictReader(open(B+f,encoding='utf8')))
M=[ # name, own work codes, pattern on the listed name, what the own work is
 ('Bhayatmanand (Atmanand, Bhai Swami)',['BY'],r'bh[ae]*y[a]*tm|bha[iy]\s?-?swami|bhaiswami','memoir in the first person, before 1858'),
 ('Adbhutanand',['AV'],r'adbhutanand','talks in the first person, taken down'),
 ('Lalji Suthar, later Nishkulanand',['BC'],r'nishkulanand|lalji (suthar|sutar)|lalji of shekhpat','poem finished in 1830; one chapter on himself'),
 ('Shatanand',['SJ'],r'shatanand','Sanskrit history'),
 ('Adharanand (Siddhanand)',['HCS'],r'adh[a]*ranand|siddhanand','chronicle in Braj, read in translation'),
 ('Achintyanand',['HLK'],r'achint','Sanskrit history'),
 ('Bhumanand',['BH'],r'bhumanand','chronicle by years'),
 ('Prasadanand',['VC'],r'prasadanand','chronicle by journeys'),
 ('Shukanand',['SK'],r'shukanand|shukmuni','short prose pieces, some of doubtful origin'),
 ('Gunatitanand',['SV'],r'gunatitanand|mulji sharma','talks taken down'),
 ('Gumanji, later Vasudevcharandas',['HC'],r'guman|vasudevcharan','verse life'),
 ('Monji, attendant',['MJ'],r'^mon[a]?ji|monji','talks taken down'),
]
A={a['attestation_id']:a for a in rd('03_database/csv/attestations.csv')}; ev=collections.defaultdict(list)
for a in A.values(): ev[a['event_id']].append(a)
P=collections.defaultdict(list)
for p in rd('03_database/csv/attestation_people.csv'): P[p['attestation_id']].append(p)
T,D=[],[]
for name,own,pat,what in M:
    seen={}
    for a in A.values():
        if a['work'] in own: continue
        for p in P[a['attestation_id']]:
            if re.search(pat,p['name_english'],re.I) and p['role']!='narrator': seen.setdefault(a['event_id'],[]).append((a,p['role']))
    c=collections.Counter()
    for e,L in seen.items():
        cl=max(x['anomaly_class'] for x,_ in L); has=any(x['work'] in own for x in ev[e]); pub='public' if cl in('A3','A4') else 'inner or knowledge' if cl in('A1','A2') else 'none'
        c[pub]+=1; c[pub+' own']+=has
        D.append(dict(man=name,own_work=' '.join(own),event_id=e,anomaly_class=cl,kind=pub,in_own_work='yes' if has else 'no',told_by=' '.join(sorted({x['work'] for x,_ in L})),roles=' '.join(sorted({r for _,r in L if r})),report=L[0][0]['attestation_id'],title=L[0][0]['title'],locator=L[0][0]['locator']))
    T.append(dict(man=name,own_work=' '.join(own),what_it_is=what,episodes_others_place_him_in=len(seen),in_own_work=sum(v for k,v in c.items() if k.endswith(' own')),public_or_physical=c['public'],of_these_in_own_work=c['public own'],inner_or_knowledge=c['inner or knowledge'],of_these_in_own_work_too=c['inner or knowledge own']))
o=B+'05_analysis/own_voice/'
for f,R in(('summary.csv',T),('episodes.csv',sorted(D,key=lambda d:(d['man'],d['in_own_work'],d['event_id'])))):
    w=csv.DictWriter(open(o+f,'w',encoding='utf8',newline=''),list(R[0]),lineterminator='\n'); w.writeheader(); w.writerows(R)
for t in T: print(t['man'][:34].ljust(35),t['own_work'],t['episodes_others_place_him_in'],'own',t['in_own_work'],'| public',t['public_or_physical'],'own',t['of_these_in_own_work'],'| inner',t['inner_or_knowledge'],'own',t['of_these_in_own_work_too'])
