import pickle,numpy as np
from fit import feat
E,P=pickle.load(open('pairs.pkl','rb')); b=pickle.load(open('beta.pkl','rb')); S,PM=pickle.load(open('groups.pkl','rb'))
A=1/(1+np.exp(-np.array([feat(p) for p in P])@b))
o=[]; seen=set()
for p,a in sorted(zip(P,A),key=lambda x:-x[1]):
    x,y=E[p[0]],E[p[1]]; i,j=x['id'][3:],y['id'][3:]
    if S[i]==S[j]: continue
    k=tuple(sorted((S[i],S[j])))
    if k in seen: continue
    seen.add(k); o.append((a,x,y))
for t in(.8,.7,.6,.5,.4,.3,.2): print(t,sum(1 for q in o if q[0]>=t))
x=lambda t:t[:150]
for n,(a,p,q) in enumerate([z for z in o if z[0]>=.38]):
    print(f"@{n} {a:.2f} {p['id'][3:]}~{q['id'][3:]} [{p['place_en'][:14]}/{q['place_en'][:14]}] {p['work']}/{q['work']} A: {p['title'][:100]} :: {p['sequence'][:260]} ## B: {q['title'][:100]} :: {q['sequence'][:260]}")
pickle.dump([(p['id'][3:],q['id'][3:]) for a,p,q in o if a>=.38],open('cross.pkl','wb'))
