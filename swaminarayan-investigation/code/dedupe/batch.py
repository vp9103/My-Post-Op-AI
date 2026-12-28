import pickle,numpy as np,json,re,os
from scipy.cluster.hierarchy import linkage,leaves_list
from scipy.spatial.distance import squareform
from fit import feat
E,P=pickle.load(open('pairs.pkl','rb')); b=pickle.load(open('beta.pkl','rb')); n=len(E)
A=1/(1+np.exp(-np.array([feat(p) for p in P])@b)); D=np.ones((n,n),dtype=np.float32); np.fill_diagonal(D,0)
for p,a in zip(P,A): D[p[0],p[1]]=D[p[1],p[0]]=1-a
Z=linkage(squareform(D,checks=False),'average'); L=list(leaves_list(Z))
# distance between neighbours in leaf order -> cut points
B=[];cur=[]; target=430
for k,i in enumerate(L):
    cur.append(i)
    if len(cur)>=target and k+1<len(L):
        nxt=L[k+1]
        if D[i,nxt]>.97 and D[cur[-8:]][:,L[k+1:k+9]].min()>.93 or len(cur)>=target+60: B.append(cur);cur=[]
if cur: B.append(cur)
os.makedirs('batches',exist_ok=True); pickle.dump((L,B,A),open('batches.pkl','wb'))
for k,c in enumerate(B,1):
    with open(f'batches/b{k}.txt','w',encoding='utf8') as f:
        for i in c:
            r=E[i]; ppl=', '.join(p.get('name_en','')[:28] for p in r['people'][:4])
            f.write(f"{r['id'][3:]} | {r['work']} | {r['agent'][:28] if r['agent']!='Swaminarayan' else 'S'} | {r['place_en'][:30]} | {ppl} | {r['title'][:90]} :: {r['sequence'][:210]}\n")
    print(k,len(c),os.path.getsize(f'batches/b{k}.txt'))
x=np.zeros(n,int)
for k,c in enumerate(B): x[c]=k
print('pairs p>=.5 across batches',sum(1 for p,a in zip(P,A) if a>=.5 and x[p[0]]!=x[p[1]]),'within',sum(1 for p,a in zip(P,A) if a>=.5 and x[p[0]]==x[p[1]]))
