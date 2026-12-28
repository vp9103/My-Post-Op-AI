"""Assemble the evidence database from the reading records, census, external records and dossiers.
Run:  python3 code/build_db.py            (from the project folder; PYTHONDONTWRITEBYTECODE=1 recommended)
Writes 03_database/csv/*.csv, 03_database/evidence.sqlite, 03_database/evidence.json, 03_database/evidence.xlsx and 08_validation/db_totals.json.
Identifiers: AT.<block>.<line> = one attestation, stable as long as the reading file is not reordered;
EV.<...> = one event, named after its earliest attestation under the strict rule; EP.<...> the same under the permissive rule."""
import json,glob,csv,re,os,sys,collections,sqlite3,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import names as N
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(P)
rd=lambda p:list(csv.DictReader(open(p,encoding='utf8')))
WK={r['code']:r for r in rd('03_database/src/work_codes.csv')}
READ={'full':'READ','READ':'READ','READ-OCR':'READ-OCR','partial (pages missing)':'READ-OCR (pages missing in the scan)'}
OCR_WORKS={'HD','BY'}   # read from our own machine reading of page images, whatever the reader wrote
def load():
    A,CH,NO,GE=[],[],[],[]
    out={r['report_id'] for r in rd('03_database/src/excluded_reports.csv')}; hit=set()   # rule A9: modern lives, prefaces, insertions
    for f in sorted(glob.glob('03_database/extract/*.jsonl')):
        b=os.path.basename(f)[:-6]
        for i,l in enumerate(open(f,encoding='utf8'),1):
            r=json.loads(l); r['block']=b; r['n']=i
            r['id']={'episode':'AT','chapter':'PS','note':'NT','generic':'GN'}[r['type']]+f'.{b}.{i:03d}'
            if r['id'] in out: hit.add(r['id']); continue
            {'episode':A,'chapter':CH,'note':NO,'generic':GE}[r['type']].append(r)
    assert hit==out,out-hit
    return A,CH,NO,GE
def agent(a):
    if a=='Swaminarayan': return 'Swaminarayan'
    if a.startswith('influence'): return 'experience attributed to his influence'
    if a.startswith('disciple'): return 'disciple'
    return 'other being or person'
BASIS={'P1':'author personally took part','P2':'author saw an object or aftermath','P3':'author names an informant who took part','P4':'narrator attributes speech or acts without saying how it was learned','P5':'crowd reported without individual accounts','P6':'repeats an earlier work','P7':'source relationship unknown'}
JT=lambda x:';'.join(map(str,x)) if isinstance(x,(list,tuple)) else str(x or '').replace(', ',';').replace(',',';')
def ddist(code):
    w=WK[code]; a=int(w['ce_from']); 
    d=a-1830
    if code in('BC','SJ','VA','HS','HV','AC'): return 'D1-D3'
    return 'D3' if d<=30 else 'D4'
GD=str.maketrans('૦૧૨૩૪૫૬૭૮૯०१२३४५६७८९','01234567890123456789')
import datetime as _dt
MON=[('chaitra|ચૈત્ર|चैत्र',1),('vais?h?akh|વૈશાખ|वैशाख',2),('je(?:th|shtha)|jyesh?tha?|જ્યેષ્ઠ|જેઠ|ज्येष्ठ',3),('as?h?adha?|અષાઢ|આષાઢ|आषाढ',4),('s?h?ra?va[mn]a?n?a?\\b|shravan|શ્રાવણ|श्रावण',5),('bhad(?:ra|ar)(?:pad|v)a?|ભાદરવ|ભાદ્ર|भाद्र',6),('ash?vin|\\baso\\b|આસો|આશ્વિન|आश्विन',7),('k[aā]rtt?[ai]k|કાર્ત[િક]|कार्तिक',8),('m[aā]gs?h?a?r|margashirsh|માગ[શસ]ર|માર્ગ|मार्ग',9),('posh|paush|પોષ|पौष',10),('\\bmaha\\b|\\bmagh|મહા|માઘ|माघ',11),('phagan|fagan|phalgun|ફાગણ|ફાલ્ગુન|फाल्गुन',12)]
_cache={}
def convdate(s):
    """Samvat year (and month, half, day where given) -> CE interval. Karttikadi reckoning first, as used in Gujarat; Chaitradi alternative widens the interval."""
    s=str(s or '').translate(GD); allys=[int(x) for x in re.findall(r'\b(1[789]\d\d)\b',s)]
    if not allys: return '','','none stated' if not s.strip() else 'no year stated'
    ys=[int(x) for x in re.findall(r'(?i)(?:samvat|sam\.?|v\.?\s?s\.?|\bs\.?|સંવત્?|संवत्?)\s*(1[789]\d\d)\b',s)]
    if not ys:
        ys=[y for y in allys if y>=1837]   # no era named: 1837 or later can only be Samvat within his lifetime
        if not ys: return str(min(allys)),str(max(allys)),'year taken as CE (no era named)'
    y=ys[0]
    if not 1790<=y<=1960: return '','','year outside range'
    mon=[k for p,k in MON if re.search(p,s,re.I)]; h=re.search(r'(?i)\b(sud|shukla|bright|vad|krishna|dark)|(શુદ|સુદ|શુક્લ)|(વદ|કૃષ્ણ)',s); d=re.search(r'(?i)(?:sud|vad|શુદિ?|સુદિ?|વદિ?|bright|dark)\s*(\d{1,2})\b',s)
    if len(set(ys))==1 and len(set(mon))==1 and h and d and 1<=int(d.group(1))<=15:
        pak='sud' if (h.group(2) or (h.group(1) or '').lower() in('sud','shukla','bright')) else 'vad'; k=(y,mon[0],pak,int(d.group(1)))
        if k not in _cache:
            import samvat; r=samvat.convert(*k); _cache[k]=sorted({str(x[0]) for q in('K','C') for x in r.get(q,[])})
        c=_cache[k]
        if c: return c[0],c[-1],'day computed (tithi at sunrise); '+('one candidate' if len(c)==1 else f'{len(c)} candidates')
    return str(min(ys)-57),str(max(ys)-56),'year only: S.year minus 57 to minus 56'
class UF:
    def __init__(s): s.p={}
    def f(s,x):
        s.p.setdefault(x,x)
        while s.p[x]!=x: s.p[x]=s.p[s.p[x]]; x=s.p[x]
        return x
    def u(s,a,b): a,b=s.f(a),s.f(b); s.p[max(a,b)]=min(a,b)
ORDER={c:i for i,c in enumerate('SS MV MK VA DH SJ HD BC HS HV AC PP BY LC HK PM GP GL GV SV HLK HCS HC SK BH AV VC MJ NG PL RJ KL VD AN AK'.split())}
def cluster(A,rule):
    """join attestations by the reviewed pair judgements; S = same under the strict rule, P = same under the permissive rule too"""
    u=UF(); ids={r['id'] for r in A}
    for r in A: u.f(r['id'])
    for j in rd('05_analysis/dedupe/pair_judgements.csv'):
        if j['a'] in ids and j['b'] in ids and (j['judgement']=='P' or (rule=='strict' and j['judgement']=='S')): u.u(j['a'],j['b'])
    G=collections.defaultdict(list)
    for r in A: G[u.f(r['id'])].append(r)
    return [sorted(g,key=lambda r:(ORDER.get(r['work'],99),r['block'],r['n'])) for g in G.values()]
def main():
    A,CH,NO,GE=load(); T=collections.OrderedDict()
    T['works']=rd('02_census/works.csv'); T['work_codes']=list(WK.values()); T['excluded_reports']=rd('03_database/src/excluded_reports.csv'); T['repositories']=rd('02_census/repositories.csv'); T['manuscripts']=rd('02_census/manuscripts.csv'); T['library_catalogue_records']=rd('02_census/bl_records_1800_1832.csv')
    cov=collections.defaultdict(lambda:[0,0,0,0,0])
    ps=[]
    ep=collections.Counter(r['block'] for r in A)
    for r in CH: ps.append(dict(passage_id=r['id'],work=r['work'],locator=r['loc'],read_status='READ-OCR' if r['work'] in OCR_WORKS and READ[r['read']]=='READ' else READ[r['read']],verses=r.get('n_verses') or '',summary=r['summary'],episodes_recorded=r['n_episodes'],zero_findings='yes' if not r['n_episodes'] else 'no'))
    T['passages']=ps
    ev_of={}; evs=[]; ep_of={}
    for rule,pre,mp in(('strict','EV',ev_of),('permissive','EP',ep_of)):
        for g in cluster(A,rule):
            e=pre+g[0]['id'][2:]
            for r in g: mp[r['id']]=e
            if rule=='strict': evs.append((e,g))
    people={}; ap=[]; places={}
    at=[]
    for r in A:
        w=WK[r['work']]; pl=N.place_key(r['place_en'])
        if pl:
            q=places.setdefault(pl,dict(place_id='PL.'+re.sub('[^A-Za-z]','',pl),normalised=pl if not pl.startswith('SK:') else '',spellings=collections.Counter(),original=collections.Counter(),n=0)); q['spellings'][r['place_en']]+=1; q['original'][r['place_orig']]+=1; q['n']+=1
        named=0
        for p in r['people']:
            k=N.person_key(p); pid=''
            if k:
                pid='PE.'+re.sub(r'[^A-Za-z]+','',k.split(':',1)[1]) ; named+=1
                q=people.setdefault(pid,dict(person_id=pid,normalised=k[4:] if k.startswith('PER:') else '',match='reviewed alias list' if k.startswith('PER:') else 'consonant skeleton only; may join different people',spellings=collections.Counter(),original=collections.Counter(),prior=collections.Counter(),exp=collections.Counter(),n=0))
                q['spellings'][p.get('name_en','')]+=1; q['original'][p.get('name_orig','')]+=1; q['n']+=1
                if p.get('prior'): q['prior'][p['prior']]+=1
                if p.get('expertise'): q['exp'][p['expertise']]+=1
            ap.append(dict(attestation_id=r['id'],person_id=pid,name_original=p.get('name_orig',''),name_english=p.get('name_en',''),role=p.get('role',''),prior_affiliation=p.get('prior',''),expertise=p.get('expertise','')))
        at.append(dict(attestation_id=r['id'],event_id=ev_of[r['id']],event_id_permissive=ep_of[r['id']],work=r['work'],author=w['author'],locator=r['loc'],page=r.get('page',''),title=r['title'],agent=r['agent'],agent_group=agent(r['agent']),place_original=r['place_orig'],place_english=r['place_en'],date_original=r['date_text'],crowd=r['crowd'],sequence=r['sequence'],asserted_anomaly=r['asserted_anomaly'],anomaly_class=r['class'],types=JT(r['types']),proximity=r['proximity'],basis=BASIS[r['proximity']],basis_note=r['proximity_basis'],date_distance=ddist(r['work']),written=w['date_text'],named_people=named,quote_original=r['quote'],quote_translation=r['quote_tr'],ordinary_notes='; '.join(map(str,r['ordinary_notes'])) if isinstance(r['ordinary_notes'],list) else r['ordinary_notes'],flags='; '.join(map(str,r['flags'])) if isinstance(r['flags'],list) else str(r['flags']),source_url=w['url'],accessed='2026-12-28',coder='smaller language model under written rules; quotations machine-checked against the text'))
    T['attestations']=at
    dos=collections.defaultdict(set)
    if os.path.exists('05_analysis/dedupe/dossier_links.csv'):
        for l in rd('05_analysis/dedupe/dossier_links.csv'):
            if l['attestation_id'] in ev_of: dos[ev_of[l['attestation_id']]].add(l['case_id'])
    ET=[]; JU={r['place']:r for r in rd('03_database/src/jurisdictions.csv')}
    CLS='A0 A1 A2 A3 A4'.split()
    for e,g in evs:
        f=g[0]; works=sorted({r['work'] for r in g},key=lambda c:ORDER.get(c,99)); prox=min((r['proximity'] for r in g),key=lambda p:{'P1':0,'P2':1,'P3':2,'P5':4,'P4':3,'P6':6,'P7':5}[p])
        cl=[r['class'] for r in g]
        ET.append(dict(event_id=e,title=f['title'],agent=f['agent'],agent_group=collections.Counter(agent(r['agent']) for r in g).most_common(1)[0][0],place=f['place_en'],place_normalised=(N.place_key(f['place_en']) or '').replace('SK:','?'),date_original=next((r['date_text'] for r in g if r['date_text']),''),
            ce_from='',ce_to='',date_note='',jurisdiction=JU.get(N.place_key(f['place_en']) or '',{}).get('authority_about_1800_1830','not assigned'),
            earliest_work=f['work'],earliest_written=WK[f['work']]['date_text'],n_attestations=len(g),n_works=len(works),works=' '.join(works),best_proximity=prox,class_earliest=f['class'],class_min=min(cl),class_max=max(cl),class_disagrees='yes' if len(set(cl))>1 else 'no',types=';'.join(sorted({t for r in g for t in r['types']})),
            dossiers=' '.join(sorted(dos.get(e,()))),default_status='see dossier' if dos.get(e) else 'uncertain report',status_reason='' if dos.get(e) else 'Rule: devotional source(s) only, no external record of the event found, not individually examined'))
    for x in ET: x['ce_from'],x['ce_to'],x['date_note']=convdate(x['date_original'])
    T['events']=ET; T['jurisdictions']=list(JU.values()); T['editions']=rd('03_database/src/editions.csv'); T['unread_material']=rd('02_census/unread_material.csv'); T['duplicate_judgements']=rd('05_analysis/dedupe/pair_judgements.csv')
    T['claims']=[dict(claim_id='CL'+a['attestation_id'][2:],attestation_id=a['attestation_id'],event_id=a['event_id'],claim=a['asserted_anomaly'],anomaly_class=a['anomaly_class'],proximity=a['proximity']) for a in at if a['asserted_anomaly']]
    top=lambda c,n=6:' | '.join(k for k,_ in c.most_common(n) if k)
    T['people']=[dict(person_id=q['person_id'],normalised=q['normalised'] or top(q['spellings'],1),spellings=top(q['spellings'],12),original_script=top(q['original'],8),prior_affiliation_reported=top(q['prior'],5),expertise_reported=top(q['exp'],4),mentions=q['n'],match_basis=q['match']) for q in sorted(people.values(),key=lambda q:-q['n'])]
    T['attestation_people']=ap
    WR=re.compile(r'(?i)witness|observ|saw|beneficiar|subject|particip|informant|recipient|examin|tester|sceptic|skeptic|percipient|patient')
    T['witnesses']=[dict(witness_id=f"WT{i:05d}",event_id=ev_of[x['attestation_id']],**x) for i,x in enumerate((x for x in ap if WR.search(x['role'])),1)]
    T['places']=[dict(place_id=q['place_id'],normalised=q['normalised'] or top(q['spellings'],1),spellings=top(q['spellings'],10),original_script=top(q['original'],6),mentions=q['n'],match_basis='reviewed alias list' if q['normalised'] else 'first word only') for q in sorted(places.values(),key=lambda q:-q['n'])]
    T['notes']=[dict(note_id=r['id'],work=r['work'],locator=r['loc'],title=r['title'],text=r['text'],quote_original=r['quote'],quote_translation=r['quote_tr'],tags=JT(r['tags'])) for r in NO]
    T['generic_claims']=[dict(generic_id=r['id'],work=r['work'],locator=r['loc'],title=r['title'],text=r['text'],quote_original=r['quote'],quote_translation=r['quote_tr'],tags=JT(r['tags'])) for r in GE]
    ex=[]
    for l in open('03_database/external_records.jsonl',encoding='utf8'):
        r=json.loads(l); r.pop('raw_file',None); r.pop('quote_check',None); r.pop('verbatim_ocr_passage',None); ex.append({k:(v if not isinstance(v,(list,dict)) else json.dumps(v,ensure_ascii=False)) for k,v in r.items()})
    keys=[]; [keys.append(k) for r in ex for k in r if k not in keys]; T['external_records']=[{k:r.get(k,'') if r.get(k) is not None else '' for k in keys} for r in ex]
    co=[json.loads(l) for l in open('03_database/comparators.jsonl',encoding='utf8')]; keys=[]; [keys.append(k) for r in co for k in r if k not in keys]
    T['comparators']=[{k:(r.get(k,'') if not isinstance(r.get(k),(list,dict)) else json.dumps(r[k],ensure_ascii=False)) for k in keys} for r in co]
    for t in('case_attestations','source_dependencies','case_people','case_traces','case_alternatives','adjudications'): T[t]=rd(f'03_database/csv/{t}.csv')
    T['science_sources']=rd('05_analysis/science_sources.csv')
    os.makedirs('03_database/csv',exist_ok=True); keep={'case_attestations','source_dependencies','case_people','case_traces','case_alternatives','adjudications'}
    dbp='03_database/evidence.sqlite'
    if os.path.exists(dbp): os.remove(dbp)
    db=sqlite3.connect(dbp)
    PK={'works':'work_id','work_codes':'code','repositories':'repo_id','manuscripts':'ms_id','passages':'passage_id','attestations':'attestation_id','events':'event_id','claims':'claim_id','people':'person_id','places':'place_id','notes':'note_id','generic_claims':'generic_id','external_records':'id','comparators':'id','editions':'edition_id','unread_material':'id','witnesses':'witness_id','jurisdictions':'place'}
    tot={}
    for t,R in T.items():
        for r in R:
            for k,v in r.items():
                if isinstance(v,(list,dict,tuple)): r[k]='; '.join(map(str,v)) if not isinstance(v,dict) else json.dumps(v,ensure_ascii=False)
        F=list(R[0].keys()); tot[t]=len(R)
        if t not in keep and t not in('repositories','manuscripts','works','library_catalogue_records','science_sources','work_codes','jurisdictions','editions','unread_material','duplicate_judgements'):
            w=csv.DictWriter(open(f'03_database/csv/{t}.csv','w',encoding='utf8',newline=''),F,lineterminator='\n'); w.writeheader(); w.writerows(R)
        pk=PK.get(t); assert not pk or len({r[pk] for r in R})==len(R),(t,'duplicate key')
        db.execute(f'create table "{t}" ('+','.join(f'"{c}"'+(' primary key' if c==pk else '') for c in F)+')'); db.executemany(f'insert into "{t}" values ('+','.join('?'*len(F))+')',[tuple(r[c] for c in F) for r in R])
    for t,c in(('attestations','event_id'),('attestations','work'),('attestation_people','person_id'),('attestation_people','attestation_id'),('case_attestations','case_id')): db.execute(f'create index "ix_{t}_{c}" on "{t}"("{c}")')
    db.execute('create virtual table search using fts5(kind,id,work,locator,title,body)')
    db.executemany('insert into search values(?,?,?,?,?,?)',[('attestation',a['attestation_id'],a['work'],a['locator'],a['title'],a['sequence']+' '+a['asserted_anomaly']+' '+a['quote_original']) for a in at]+[('note',n['note_id'],n['work'],n['locator'],n['title'],n['text']+' '+n['quote_original']) for n in T['notes']]+[('generic',n['generic_id'],n['work'],n['locator'],n['title'],n['text']+' '+n['quote_original']) for n in T['generic_claims']]+[('external',x['id'],'EXT',x.get('page',''),x.get('title',''),str(x.get('confirms',''))+' '+str(x.get('quote',''))) for x in T['external_records']])
    db.commit(); db.execute('vacuum'); db.close()
    json.dump({'generated':'code/build_db.py','tables':T},open('03_database/evidence.json','w',encoding='utf8'),ensure_ascii=False)
    tot['events_permissive']=len(set(ep_of.values())); json.dump(tot,open('08_validation/db_totals.json','w'),indent=1)
    try:
        from openpyxl import Workbook
        wb=Workbook(write_only=True); ILL=re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f]')
        for t in('events','attestations','works','work_codes','repositories','manuscripts','external_records','case_attestations','source_dependencies','case_alternatives','case_traces','case_people','adjudications','people','witnesses','places','jurisdictions','editions','unread_material','comparators','passages'):
            ws=wb.create_sheet(t[:31]); F=list(T[t][0].keys()); ws.append(F)
            for r in T[t]: ws.append([ILL.sub('',str(r[c]))[:32000] if not isinstance(r[c],(int,float)) else r[c] for c in F])
        wb.save('03_database/evidence.xlsx')
    except ImportError: print('openpyxl missing: no xlsx')
    print(json.dumps(tot,indent=0))
if __name__=='__main__': main()
