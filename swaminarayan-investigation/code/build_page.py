"""Build the reading page (index.html + 3 JSON files) from the paper and the database. Usage: build_page.py OUTDIR"""
import csv,json,os,re,subprocess,sys,yaml,glob
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(P);O=sys.argv[1];os.makedirs(O,exist_ok=True)
R=lambda p:list(csv.DictReader(open(p,encoding='utf8')))
v=json.load(open('06_paper/paper_numbers.json'));A=R('03_database/csv/attestations.csv');E=R('03_database/csv/events.csv')
WK={r['code']:r['short_title'] for r in R('03_database/src/work_codes.csv')}
REPO='https://github.com/vp9103/My-Post-Op-AI/blob/claude/gallant-galileo-3pgn7g/swaminarayan-investigation/'
def dump(n,rows):
    with open(f'{O}/{n}','w',encoding='utf8') as f: f.write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rows)+'\n]\n')
F=R('05_analysis/cumulative/filters.csv')
lab=['All distinct episodes','A public or physical event is claimed','The author was there or saw a trace','It would conflict with known limits','Written by about 1848 by someone who knew him']
fun=[[l,int(f['events left'])] for l,f in zip(lab,F)]+[['Deciding observation recorded, all six conditions met',0]]
ADJ={r['case_id']:r for r in R('03_database/csv/adjudications.csv')};G=[k for k in next(iter(ADJ.values())) if k.startswith('gate')]
assert not any(all(a[g]=='pass' for g in G) for a in ADJ.values())
cs=[]
for f in sorted(glob.glob('04_dossiers/src/D*.yaml')):
    d=yaml.safe_load(open(f,encoding='utf8'));a=ADJ[d['id']];t=lambda k:re.sub(r'\s+',' ',str(d.get(k) or '')).strip()
    cs.append(dict(id=d['id'],title=d['title'],gates=[a[g] for g in G],summary=t('summary'),occ=t('occasion_status'),anom=t('anomaly_status'),aff=t('affirmative'),scep=t('sceptical'),**{'raise':t('raise')},lower=t('lower'),url=REPO+f'04_dossiers/{d["id"]}_{d["slug"]}.md'))
X=[r for r in R('03_database/csv/external_records.csv') if r['record_type']=='source']
ext=[dict(id=r['id'],what=(r['author']+', ' if r['author'] else '')+r['title'],year=r['year_written'] or r['year_printed'],yes=r['confirms'],no=r['does_not_confirm'],url=r['url']) for r in X]
un=[dict(m=r['material'],e=r['extent'],c=r['coverage_so_far'].replace('KW','searched by keyword').replace('NONE','nothing').replace('CAT','catalogue entry only'),r=r['chance_of_changing_findings']) for r in R('02_census/unread_material.csv') if not r['coverage_so_far'].startswith(('READ in full','READ-OCR'))]
un.sort(key=lambda r:['high','medium','low'].index(r['r'].split()[0]) if r['r'].split()[0] in('high','medium','low') else 3)
dump('summary.json',[dict(k=k,v=x) for k,x in dict(funnel=fun,gates=['Occasion','Deciding observation','Observer','Date and text','Ordinary explanations','Principle'],cases=cs,ext=ext,unread=un).items()])
ppl={}
for r in A: ppl.setdefault(r['event_id'],set()).update(x for x in re.split(r'[;|]',r['named_people'] or '') if x.strip())
used={w for e in E for w in re.split(r'[; ]+',e['works']) if w}
ev=[dict(i=e['event_id'],t=e['title'],a=e['agent'],p=e['place'],d=e['date_original'],w=[w for w in re.split(r'[; ]+',e['works']) if w],c=e['class_earliest'],x=e['best_proximity'],k=' '.join(sorted(ppl.get(e['event_id'],())))+' '+e['types'].replace(';',' ')) for e in E]
dump('episodes.json',[dict(works={w:WK[w] for w in sorted(used)})]+ev)
dump('reports.json',[dict(e=r['event_id'],i=r['attestation_id'],w=r['work'],l=r['locator'],g=r['page'],s=r['sequence'],q=r['quote_original'],t=r['quote_translation'],c=r['anomaly_class'],x=r['proximity'],n=r['ordinary_notes'],u=r['source_url']) for r in A])
md=open('06_paper/PAPER.md',encoding='utf8').read();html=subprocess.run(['pandoc','-f','markdown-auto_identifiers+gfm_auto_identifiers','-t','html','--id-prefix=p-'],input=md,capture_output=True,text=True,check=True).stdout
html=re.sub(r'\(?<code>((?:0\d_|code/)[\w./-]+)</code>',lambda m:m.group(0).replace('<code>','<a href="'+REPO+m.group(1)+'"><code>').replace('</code>','</code></a>'),html)
T=open('code/page_template.html',encoding='utf8').read().replace('@@paper@@',html)
T=re.sub(r'@@(\w+)@@',lambda m:v[m.group(1)],T);T=T.replace("const C=JSON.parse($('d')?.textContent||'null')||null;\n",'')
open(f'{O}/index.html','w',encoding='utf8').write(T)
print(len(cs),'cases',len(ext),'outside',len(un),'unread',len(ev),'episodes',len(A),'reports');assert len(ext)==int(v['ext_n']) and len(un)==int(v['unread_n'])
