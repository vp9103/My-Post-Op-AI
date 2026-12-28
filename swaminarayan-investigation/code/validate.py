"""Checks on the finished database and paper that need no source texts. Writes 08_validation/automatic_checks.csv; exit code 1 if anything fails."""
import collections,csv,gzip,json,os,re,sqlite3,sys
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(P);sys.path.insert(0,'code')
R=lambda p:list(csv.DictReader(open(p,encoding='utf8')));D='03_database/csv/';out=[]
def ck(name,bad,detail=''): out.append([name,'ok' if not bad else 'FAIL',(str(bad)[:600]+' | ' if bad else '')+detail])
T={os.path.basename(f)[:-4]:R(D+f) for f in os.listdir(D) if f.endswith('.csv')}
c=sqlite3.connect('03_database/evidence.sqlite');ck('SQLite integrity check',c.execute('pragma integrity_check').fetchone()[0]!='ok')
c.row_factory=sqlite3.Row
for r in c.execute("select name from sqlite_master where type='table'").fetchall():
    if r[0] not in T and not r[0].startswith('search'): T[r[0]]=[{k:('' if v is None else str(v)) for k,v in dict(x).items()} for x in c.execute(f'select * from "{r[0]}"')]
tabs=[r[0] for r in c.execute("select name from sqlite_master where type='table'") if os.path.exists(D+r[0]+'.csv')]
ck('CSV and SQLite hold the same number of rows in every table',[t for t in tabs if c.execute(f'select count(*) from "{t}"').fetchone()[0]!=len(T[t])],f'{len(tabs)} tables')
KEY={'works':'work_id','attestations':'attestation_id','events':'event_id','passages':'passage_id','people':'person_id','places':'place_id','external_records':'id','repositories':'repo_id','manuscripts':'ms_id','editions':'edition_id','notes':'note_id','generic_claims':'generic_id','claims':'claim_id','witnesses':'witness_id','adjudications':'case_id'}
for t,k in KEY.items(): ck(f'{t}: every {k} present and used once',[x for x,n in collections.Counter(r[k] for r in T[t]).items() if n>1 or not x],f'{len(T[t])} rows')
ids=lambda t:{r[KEY[t]] for r in T[t]};codes={r['code'] for r in T['work_codes']}
FK=[('attestations','event_id','events'),('claims','attestation_id','attestations'),('claims','event_id','events'),('attestation_people','attestation_id','attestations'),('attestation_people','person_id','people'),('witnesses','event_id','events'),('witnesses','attestation_id','attestations'),('witnesses','person_id','people'),('case_attestations','case_id','adjudications'),('source_dependencies','case_id','adjudications'),('case_traces','case_id','adjudications'),('work_codes','work_id','works')]
for t,k,u in FK: ck(f'{t}.{k} points to an existing row of {u}',sorted({r[k] for r in T[t] if r[k] and r[k] not in ids(u)}))
for t in('attestations','passages','notes','generic_claims'): ck(f'{t}: work code known',sorted({r['work'] for r in T[t]}-codes))
A=T['attestations'];E={r['event_id']:r for r in T['events']}
ck('classes are A0 to A4 and proximity P1 to P7',[r['attestation_id'] for r in A if r['anomaly_class'] not in{f'A{i}' for i in range(5)} or r['proximity'] not in{f'P{i}' for i in range(1,8)}])
g=collections.defaultdict(list)
for r in A: g[r['event_id']].append(r)
ck('events: number of reports and works agrees with the reports table',[e for e in E if int(E[e]['n_attestations'])!=len(g[e]) or int(E[e]['n_works'])!=len({r['work'] for r in g[e]})])
ck('events: best proximity agrees with the reports table',[e for e in E if E[e]['best_proximity'] not in{r['proximity'] for r in g[e]}])
p=collections.defaultdict(set)
for r in A: p[r['event_id_permissive']].add(r['event_id'])
ck('strict count is not larger than permissive count',len(E)>len(p),f'{len(E)} strict, {len(p)} permissive')
ck('every report carries a quotation and a locator',[r['attestation_id'] for r in A if not r['quote_original'].strip() or not r['locator'].strip()],f'{len(A)} reports')
ck('passages marked with no finding hold no episode',[r['passage_id'] for r in T['passages'] if r['zero_findings']=='yes' and r['episodes_recorded'] not in('0','')])
V=json.load(open('06_paper/paper_numbers.json',encoding='utf8'));n=lambda k:int(V[k].replace(',',''))
ck('paper: number of reports, strict and permissive episodes equal the database',(n('att'),n('ev_s'),n('ev_p'))!=(len(A),len(E),len(p)),f"{V['att']}, {V['ev_s']}, {V['ev_p']}")
ck('paper: agent counts add up to all episodes',n('ag_s_sw')+n('ag_s_di')+n('ag_s_in')+n('ag_s_ot')!=len(E))
ck('paper: classes add up to all episodes',sum(n(f'c_a{i}') for i in range(5))!=len(E))
ck('paper: proximity rows add up to all episodes',sum(n(f'b_p{i}') for i in range(1,6))+n('b_p67')!=len(E))
t=open('06_paper/PAPER.md',encoding='utf8').read();ck('paper: no placeholder left',re.findall(r'{{\w+}}',t))
al=t+open('06_paper/CLAIM_TABLE.md',encoding='utf8').read()+''.join(open('04_dossiers/'+f,encoding='utf8').read() for f in os.listdir('04_dossiers') if f.endswith('.md'))
hf=open('06_paper/ALL_FINDINGS.md',encoding='utf8').read()
ck('all-findings file is current: numbers, every case, every claim, every outside record',[k for k in [f"{V['att']} reports; {V['ev_s']} episodes"]+[f'## {x}.' for x in ids('adjudications')]+sorted(set(re.findall(r'\| (C\d\d) \|',open('06_paper/CLAIM_TABLE.md',encoding='utf8').read())))+[f'**{x}**' for x in ids('external_records')] if k not in hf])
ck('paper, claims and dossiers: every EXT number exists',sorted(set(re.findall(r'\bEXTN?\d{3}\b',al))-ids('external_records')))
ck('paper, claims and dossiers: every D number exists',sorted(set(re.findall(r'\bD\d\d\b',al))-ids('adjudications')))
bf=open('06_paper/BRIEF.md',encoding='utf8').read();rm=open('README.md',encoding='utf8').read()
ck('brief and README carry the current numbers',[k for k,x in(('works',f"{V['works_read']} works by followers"),('reports',f"{V['att']} reports of {V['ev_s']} to {V['ev_p']} episodes"),('unread',f"{V['unread_n']} bodies of material")) if x not in bf]+(['README unread'] if f"{V['unread_n']} bodies of material" not in rm else []))
xr={r['report_id'] for r in T['excluded_reports']} if 'excluded_reports' in T else {r['report_id'] for r in csv.DictReader(open('03_database/src/excluded_reports.csv',encoding='utf8'))}
ck('no excluded modern report is counted',sorted(xr&{r['attestation_id'] for r in A}),f'{len(xr)} excluded')
def files():
    for r,d,f in os.walk('.'):
        for x in f: yield os.path.join(r,x)
L=[f for f in files() if '__pycache__' not in f and not f.endswith(('.sqlite','.xlsx','.gz','.docx','.png','.svg'))]
CONTACT={'vadtaldhamvikas@gmail.com','karelibaug@gmail.com'} # published contact addresses of two temples
hit=lambda x:[m for m in re.findall(r'/tmp/'+r'claude|[\w.+-]+@(?:gmail|outlook|yahoo|hotmail)\.com',x) if m not in CONTACT]
ck('no local path and no private e-mail address in text files',[f for f in L if hit(open(f,encoding='utf8',errors='replace').read())],f'{len(L)} files; two published temple addresses allowed')
links=[(f,m) for f in L if f.endswith('.md') for m in re.findall(r'`((?:0\d_\w+|code)/[\w./-]+)`',open(f,encoding='utf8').read())]
ck('files named in the documents exist',sorted({m+' in '+f for f,m in links if not os.path.exists(m.rstrip('/')) and not os.path.exists(m+'.gz')}),f'{len(links)} mentions')
w=csv.writer(open('08_validation/automatic_checks.csv','w',newline='',encoding='utf8'),lineterminator='\n');w.writerow(['check','result','detail']);w.writerows(out)
bad=[o for o in out if o[1]!='ok'];print(len(out),'checks,',len(bad),'failed');[print(o) for o in bad];sys.exit(bool(bad))
