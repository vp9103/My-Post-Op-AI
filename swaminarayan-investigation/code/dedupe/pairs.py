import sys,json,glob,re,math,collections,pickle
sys.path.insert(0,'/home/user/My-Post-Op-AI/swaminarayan-investigation/code')
import names as N, numpy as np, scipy.sparse as sp
P='/home/user/My-Post-Op-AI/swaminarayan-investigation/'
E=[]
for f in sorted(glob.glob(P+'03_database/extract/*.jsonl')):
    b=f.split('/')[-1][:-6]
    for i,l in enumerate(open(f,encoding='utf8'),1):
        r=json.loads(l)
        if r['type']=='episode':
            r['id']=f'AT.{b}.{i:03d}'; r['block']=b; E.append(r)
STOP=set('''the a an and of to in on at is are was were be been he she it they them his her him their its who whom which that this these those with for from by as but or not no so then when while after before into out up down over under
says said tells told one two three all any some other another own also there here has have had do does did will would can could may might about than more most very only just now again
swaminarayan hari shri maharaj shriji nilkanth sahajanand ghanshyam him himself lord god swami devotee devotees text named place people man woman'''.split())
def stem(w):
    for s in('ings','ing','ies','ied','ed','es','s','ly'):
        if w.endswith(s) and len(w)-len(s)>=3: return w[:-len(s)]
    return w
def toks(r,names):
    t=' '.join([r['title'],r['title'],r['sequence'],r['asserted_anomaly']])
    return [stem(w) for w in re.findall(r"[a-z]+",t.lower()) if w not in STOP and len(w)>2 and w not in names]
for r in E:
    r['pk']={k for k in(N.person_key(p) for p in r['people']) if k}
    m=re.match(r'(disciple|other):(.+)',r['agent']); 
    if m:
        k=N.person_key({'name_en':m.group(2)}); 
        if k: r['pk'].add(k)
    r['pl']=N.place_key(r['place_en'])
    nm=set(w for p in r['people'] for w in re.findall('[a-z]+',(p.get('name_en') or '').lower())); nm|=set(re.findall('[a-z]+',r['place_en'].lower()))
    r['tk']=collections.Counter(toks(r,nm))
df=collections.Counter(w for r in E for w in r['tk']); V={w:i for i,w in enumerate(w for w in df if df[w]>1)}; n=len(E)
R,C,X=[],[],[]
for i,r in enumerate(E):
    for w,c in r['tk'].items():
        if w in V: R.append(i);C.append(V[w]);X.append((1+math.log(c))*math.log(n/df[w]))
M=sp.csr_matrix((X,(R,C)),shape=(n,len(V))); nr=np.sqrt(M.multiply(M).sum(1)).A1; M=sp.diags(1/np.maximum(nr,1e-9))@M
S=(M@M.T).tocsr()
pf=collections.Counter(k for r in E for k in r['pk']); lf=collections.Counter(r['pl'] for r in E if r['pl'])
pairs=[]
S=S.tocoo()
for i,j,s in zip(S.row,S.col,S.data):
    if i<j and s>=0.10:
        a,b=E[i],E[j]; sh=a['pk']&b['pk']; w=sum(math.log(n/pf[k]) for k in sh); pl=a['pl'] is not None and a['pl']==b['pl']
        if sh or pl or s>=0.35: pairs.append((i,j,float(s),float(w),max([math.log(n/pf[k]) for k in sh],default=0.),bool(pl),len(set(a['types'])&set(b['types']))/max(1,len(set(a['types'])|set(b['types'])))))
pickle.dump((E,pairs),open('pairs.pkl','wb'))
print(n,'episodes',len(pairs),'pairs; persons',len(pf),'places',len(lf)); print(pf.most_common(25)); print(sum(1 for r in E if not r['pk']),'no person key;',sum(1 for r in E if not r['pl']),'no place')
print([k for k,_ in lf.most_common(70) if k.startswith('SK')][:40])
