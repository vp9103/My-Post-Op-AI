import glob,os,re,sys
B=os.path.join(os.environ.get('WORK','work'),'mukt','txt','')
def get(f):
    L=open(f,encoding='utf8').read().split('\n')
    i=max([k for k,x in enumerate(L) if x.startswith('૬ સતીગીતા')] or [0])
    o=[]
    for x in L[i+1:]:
        if x.startswith('Previous') or x.startswith('Study'): break
        if re.search(r'[\u0a80-\u0aff]',x) and x!='ઢાળ': o.append(re.sub(r'^ઢાળ\s*-\s*','',x))
    return ' / '.join(o)
if __name__=='__main__':
    k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
    for n in range(a,b+1):
        import os
        f=B+f'{k}-{n}.txt'
        if os.path.exists(f): print(n,get(f))
