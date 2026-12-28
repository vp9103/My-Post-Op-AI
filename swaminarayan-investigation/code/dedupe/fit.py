import pickle,numpy as np,collections,json,sys
from scipy.optimize import minimize
E,P=pickle.load(open('pairs.pkl','rb')); S=pickle.load(open('sample.pkl','rb'))
one=set([7,12,13,19,22,32,35,36,38,40,43,46,48,50,51,55,58,60,61,62,64,65,67,68,78,79,83,84,87,88,89,91,92,93,94,95,97,98,99,100,101,102,103,105,110,111,114,115,116,117,119,120,121,122,123,124]); unk={33,44,52,80,82}
def feat(p):
    i,j,s,w,mx,pl,ty=p; a,b=E[i],E[j]
    pc=bool(a['pk'] and b['pk'] and not a['pk']&b['pk']); lc=bool(a['pl'] and b['pl'] and a['pl']!=b['pl'])
    return [1,s*5,min(mx,7)/3.,float(pl),ty,float(pc),float(lc),float(a['work']==b['work'])]
if __name__=='__main__':
    lab=[(p,1 if n in one else 0) for n,p in enumerate(S) if n not in unk]
    X=np.array([feat(p) for p,_ in lab]); y=np.array([l for _,l in lab])
    def fit(X,y): 
        f=lambda b:np.sum(np.logaddexp(0,-(2*y-1)*(X@b)))+.15*np.sum(b[1:]**2); return minimize(f,np.zeros(X.shape[1])).x
    b=fit(X,y); print(dict(zip('int s mx pl ty pconf lconf samework'.split(),b.round(2))))
    pr=[]
    for k in range(len(y)):
        m=np.arange(len(y))!=k; pr.append(1/(1+np.exp(-X[k]@fit(X[m],y[m]))))
    pr=np.array(pr); 
    for t in(.3,.4,.5,.6,.7): print(t,'LOO precision %.2f recall %.2f'%(y[pr>=t].mean(),(pr[y==1]>=t).mean()),(pr>=t).sum())
    print('errors',[(n,round(float(q),2),int(l)) for (n,q,l) in zip([n for n in range(len(S)) if n not in unk],pr,y) if (q>=.5)!=l])
    pickle.dump(b,open('beta.pkl','wb'))
    A=1/(1+np.exp(-np.array([feat(p) for p in P])@b)); print('pairs p>=.5',(A>=.5).sum(),'>=.7',(A>=.7).sum())
