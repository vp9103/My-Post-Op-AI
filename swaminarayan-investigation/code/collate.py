import json,glob,re,sys,os
S='/tmp/claude-0/s/753093350823/scratchpad/work/extract/'
rx=re.compile(sys.argv[1],re.I); types=set((sys.argv[2] if len(sys.argv)>2 else 'episode,note,generic').split(','))
full=len(sys.argv)>3
for f in sorted(glob.glob(S+'*.jsonl')):
    for l in open(f,encoding='utf8'):
        if not l.strip(): continue
        r=json.loads(l)
        if r['type'] not in types: continue
        t=json.dumps(r,ensure_ascii=False)
        if rx.search(t):
            if r['type']=='episode':
                print(f"## {os.path.basename(f)[:-6]} | {r['work']} {r['loc']} {r.get('page','')} | {r.get('class')} {r.get('proximity')} | {r['title']}\n   SEQ: {r.get('sequence','')}\n   ANOM: {r.get('asserted_anomaly','')} | DATE {r.get('date_text','')} PLACE {r.get('place_en','')} | PROX {r.get('proximity_basis','')}\n   Q: {r.get('quote','')} = {r.get('quote_tr','')}")
                if full: print('   ALL:',{k:v for k,v in r.items() if k not in('type','work','loc','title','sequence','quote','quote_tr','proximity_basis','asserted_anomaly')})
            else:
                print(f"-- {os.path.basename(f)[:-6]} | {r['work']} {r['loc']} {r.get('page','')} | {r['type']} | {r.get('title','')} :: {r.get('text','')}\n   Q: {r.get('quote','')} = {r.get('quote_tr','')}")
