import json,sys,glob,re,os
S='/tmp/claude-0/s/753093350823/scratchpad/work/'
tr=os.path.realpath(sys.argv[1]); files=sorted(glob.glob(sys.argv[2]))
raw=[]
for l in open(tr,encoding='utf8',errors='replace'):
    try:d=json.loads(l)
    except: continue
    m=d.get('message',{})
    if m.get('role')!='user': continue
    c=m.get('content')
    if isinstance(c,str): continue
    for b in c or []:
        if b.get('type')=='tool_result':
            x=b.get('content')
            t=x if isinstance(x,str) else ' '.join(y.get('text','') for y in x or [] if isinstance(y,dict))
            raw.append(t)
T=re.sub(r'\s+','',''.join(raw))
tot=0;hit=0
for f in files:
    s=re.sub(r'\s+','',open(f,encoding='utf8').read()); k=0;n=0
    for i in range(0,len(s)-60,500):
        n+=1; k+= s[i:i+40] in T
    tot+=n;hit+=k; print(os.path.basename(f),f'{k}/{n}')
print('coverage',hit,tot,round(100*hit/tot,1),'% ; tool output chars',len(T))
