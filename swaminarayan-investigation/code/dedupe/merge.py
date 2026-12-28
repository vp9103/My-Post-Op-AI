import csv,glob,pickle,re,collections,json
E,P=pickle.load(open('pairs.pkl','rb')); ids={r['id'][3:]:r for r in E}
S={};PM={}
for k in range(1,8):
    for r in csv.DictReader(open(f'batches/g{k}.csv')): 
        assert r['id'] in ids and r['id'] not in S,r; S[r['id']]=f"{k}:{r['strict']}"; PM[r['id']]=f"{k}:{r['permissive']}"
print('ids',len(S),'of',len(ids),'strict',len(set(S.values())),'permissive',len(set(PM.values())))
one=set([7,12,13,19,22,32,35,36,38,40,43,46,48,50,51,55,58,60,61,62,64,65,67,68,78,79,83,84,87,88,89,91,92,93,94,95,97,98,99,100,101,102,103,105,110,111,114,115,116,117,119,120,121,122,123,124]); unk={33,44,52,80,82}
key=collections.defaultdict(list)
for i,r in ids.items(): key[(r['work'],r['loc'][:18],r['title'][:75])].append(i)
t=open('/root/.claude/projects/-home-user-My-Post-Op-AI/3f277cf3-4f5b-5bb2-a50a-1b6e95a0b848/tool-results/bxqlfbn2t.txt',encoding='utf8').read()
tp=fp=fn=tn=0; miss=0
for m in re.finditer(r'(?m)^#(\d+) .*\n A (.*)\n B (.*)',t):
    n=int(m[1]); 
    if n in unk: continue
    q=[]
    for s in(m[2],m[3]):
        w,rest=s.split(' ',1); parts=rest.split('|'); loc=parts[0]; title='|'.join(parts[3:]).split(' :: ')[0]
        c=key.get((w,loc,title),[]); q.append(c[0] if c else None)
    if None in q: miss+=1; continue
    same=S[q[0]]==S[q[1]]; g=n in one
    if same and g: tp+=1
    elif same: fp+=1; print('FP',n,q,ids[q[0]]['title'][:60],'//',ids[q[1]]['title'][:60])
    elif g: fn+=1; print('FN',n,q,S[q[0]],S[q[1]],ids[q[0]]['title'][:60],'//',ids[q[1]]['title'][:60])
    else: tn+=1
print('tp',tp,'fp',fp,'fn',fn,'tn',tn,'unmatched',miss,'precision',round(tp/(tp+fp),3),'recall',round(tp/(tp+fn),3))
pickle.dump((S,PM),open('groups.pkl','wb'))
c=collections.Counter(collections.Counter(S.values()).values()); print('group sizes',sorted(c.items()))
