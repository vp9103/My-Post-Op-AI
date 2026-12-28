#!/usr/bin/env python3
"""Write 06_paper/ALL_FINDINGS.md: everything found so far in one self-contained text file,
for a second reader (a person or another AI system). Generated from the database, the case files
and the built paper; run after build_paper.py."""
import csv, json, glob, os, re, yaml
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO='https://github.com/vp9103/My-Post-Op-AI/tree/claude/gallant-galileo-3pgn7g/swaminarayan-investigation'
rd=lambda p:list(csv.DictReader(open(f'{ROOT}/{p}',encoding='utf8')))
tx=lambda p:open(f'{ROOT}/{p}',encoding='utf8').read()
c1=lambda s:' '.join(str(s or '').split())
cell=lambda s:c1(s).replace('|','/')
W=json.load(open(f'{ROOT}/04_dossiers/src/works.json',encoding='utf8')); QBC=json.load(open(f'{ROOT}/04_dossiers/src/quotes_bc.json',encoding='utf8'))
BASIS={'part':'author took part','aftermath':'author saw an aftermath','interview':'author names a participant as informant','attrib':'narrator says what people said and did','crowd':'crowd only','repeat':'repeats another work','external':'outside source on an observable part','unknown':'how the author knew is not stated','none':'tells the setting, no wonder'}
STATE={'I':'independent','D':'copied or same author','PD':'probably connected','U':'connection unknown'}
G=['occurrence','critical observation','observer','timing and provenance','alternatives','principle']
A=rd('03_database/csv/attestations.csv'); EV=rd('03_database/csv/events.csv'); X=rd('03_database/csv/external_records.csv'); CO=rd('03_database/csv/comparators.csv'); WC=rd('03_database/src/work_codes.csv')
U=[u for u in rd('02_census/unread_material.csv') if not u['coverage_so_far'].startswith(('READ in full','READ-OCR'))]
ERR=rd('01_log/error_log.csv'); ACQ=rd('07_acquisition/acquisition_list.csv'); FP=rd('05_analysis/cumulative/first_person_reports.csv')
D=[yaml.safe_load(open(f,encoding='utf8')) for f in sorted(glob.glob(f'{ROOT}/04_dossiers/src/D*.yaml'))]
perm=len({e['event_id_permissive'] for e in A}); L=[]; o=L.append
def demote(t,n): return re.sub(r'^(#+)',lambda m:'#'*min(6,len(m[1])+n),t,flags=re.M)
nw=len({a['work'] for a in A}); NR=re.search(r'(\d+) works by followers were read in full',tx('06_paper/PAPER.md'))[1]
o(f'''# Reported supernatural acts of Swaminarayan (1781-1830): all findings so far

28 December 2026. Work in progress. This one file holds the whole state of an investigation carried out by an AI system. Nothing in it has been checked by a human expert, and a second AI reading it is not peer review.

**Everything behind it** (every report, quotation, search and script) is public: {REPO}

## How to use this file

**If you are a second reader, please test this work and do not just agree with it.** It is long. Parts 1 and 2 give the answer and the argument; Part 3 has the {len(D)} cases in full; the later parts are lists to look things up in.

1. Treat every statement here as a claim to check, not as a fact. The links lead to the texts.
2. Before you read a case, look at its title and sources only, and judge the sources yourself. Then compare.
3. Give for each new finding the exact link, the page or verse, the original words and a translation. Say which documents you opened and which you know only from memory or from someone else's citation. Never invent a page, a quotation or a shelf mark.
4. Keep three questions apart: did something happen, was it extraordinary, and does it break a named principle of nature.
5. An unexplained report is not a proven wonder. A silent record is not a refutation.
6. Do not send letters or requests to anyone without the owner's consent.

**Where a second reader can add most:**

| Task | Why |
|---|---|
| Find a paper of the time: letters, court or temple daybooks, newspapers of 1820-1835 (Bombay Courier, Bombay Gazette, Bombay Samachar), agency records | One dated outside note could change a case. None has been found |
| Attack the strongest cases: D05 sweet water, D19 trances with a physician, D23 light at Jetalpur, D21 announced deaths | They carry the answer |
| Check the translations of the quoted Gujarati and Sanskrit | The machine check proves that the words are in the text, not that they were understood rightly |
| Test the independence claims in D04, D18 and D25 | The conclusions there rest on who copied whom |
| Read works nobody has read yet (Part 9) | Being read now or next, so skip these: Purushottam Lila, Kutch Lila, Aksharanand's talks, songs of Muktanand. Free: Harililamrut, Brahmanand, Tadrupanand and Balmukund, Durgpur Mahatmya, Uttar Gujaratni Lila, Bhakt Akhyan and its companions |
| Look for reports that failed, or that a participant told without the wonder | They weigh as much as successes |

**A form that can be merged back:** `case or report id | your finding | exact quotation in the original | translation | link and page | opened by you: yes/no | does it raise, lower or not change the judgment | why`.

## Codes used throughout

* **What a report claims:** A0 nothing extraordinary; A1 a private experience; A2 knowledge of hidden or future things; A3 a public outcome within natural variation; A4 a public outcome that would conflict with known limits if it happened as told.
* **How the author knew:** P1 took part; P2 saw a trace; P3 names an informant; P4 tells what people did without saying how that was learned; P5 a crowd; P6 repeats an older work; P7 not known.
* **Six conditions for a demonstrated act:** {'; '.join(f'{i} {g}' for i,g in enumerate(G,1))}. All six must be met. *Undetermined* means that the record is silent.
* **Dates:** V.S. is the Vikram Samvat year. Work codes such as BC or HCS are explained in Part 8.
* **Numbers:** {NR} works read in full; {nw} of them hold reports that count. {len(A):,} reports; {len(EV):,} episodes if doubtful duplicates are joined, {perm:,} if they are kept apart.

# Part 1. The short answer
''')
b=tx('06_paper/BRIEF.md').split('\n',4)[4]; b=b.replace('`../02_census/unread_material.csv`','Part 9'); o(b.strip()+'\n')
o('# Part 2. The paper\n')
p=tx('06_paper/PAPER.md'); p=p[p.index('## Abstract'):]
p=re.sub(r'!\[([^\]]*)\]\([^)]*\)',r'[Figure in the repository: \1]',p)
p=re.sub(r'\]\((?!https?:|#)([^)]+)\)',lambda m:']('+REPO+'/'+os.path.normpath('06_paper/'+m[1])+')',p)
o(demote(p,1).strip()+'\n')
o(f'# Part 3. The {len(D)} cases\n\nFor each case: the claim, the sources with their dates and how each author knew, the original words, who copied whom, outside traces, competing explanations, both strongest arguments and the six conditions.\n')
for c in D:
    o(f"## {c['id']}. {c['title']}\n\n**The occasion:** {c1(c['occasion_status'])}. **The wonder:** {c1(c['anomaly_status'])}.\n\n{c['summary'].strip()}\n\n**Claim:** {c1(c['claim'])}\n\n**Principle at stake:** {c1(c['principle'])}\n\n**Sources**\n")
    for a in c['attestations']:
        w=W[a['work']]; o(f"* **{a['ref']}** [{w['short']}]({w['url']}) {c1(a['loc'])}{' ('+c1(a['page'])+')' if a.get('page') else ''}; written {c1(a.get('written') or w['written'])}; {a['prox']}, {BASIS[a['basis']]}. {c1(a['says'])}")
        qq=a.get('q') or []; qq=qq if isinstance(qq,list) else [qq]; tt=a.get('tr') or []; tt=tt if isinstance(tt,list) else [tt]
        for i,x in enumerate(qq):
            v=QBC[x[4:].strip()] if x.startswith('@BC ') else x; tr=tt[i] if i<len(tt) else ''
            o(f"  * {c1(v)}"+(f" = \"{c1(tr)}\"" if tr else ''))
    o('\n**Who depends on whom:** '+c1(c['dependence_note'])+'\n')
    for e in c['edges']: o(f"* {e['from']} and {e['to']}: {STATE[e['state']]}. {c1(e['why'])}")
    if c.get('variants'): o('\n**How the versions differ**\n\n'+c['variants'].strip())
    if c.get('setting'): o('\n**Date and place:** '+c1(c['setting']))
    o('\n**People:** '+'; '.join(f"{c1(q['name'])} ({c1(q.get('role',''))}; sceptical: {c1(q.get('sceptical','not stated')) if not isinstance(q.get('sceptical'),bool) else ('yes' if q['sceptical'] else 'no')}; own account: {c1(q.get('own','not stated'))})" for q in c['people']))
    o('\n**Outside traces**\n')
    for t in c['traces']: o(f"* Expected: {c1(t['expect'])}. Looked in: {c1(t['where'])}. Result ({c1(t['type'])}): {c1(t['found'])}")
    o('\n**Competing explanations**\n')
    for a in c['alternatives']: o(f"* **{c1(a['name'])}** ({c1(a['standing'])}). Predicts: {c1(a['predicts'])}. For: {c1(a['supports']) or 'nothing found'}. Against: {c1(a['against']) or 'nothing found'}. Left open: {c1(a['left']) or 'nothing'}.")
    o(f"\n**Strongest case for:** {c1(c['affirmative'])}\n\n**Strongest case against:** {c1(c['sceptical'])}\n\n**Six conditions:** "+'; '.join(f"{i} {G[i-1]}: *{c['gates'][i][0]}* ({c1(c['gates'][i][1]).rstrip('.')})" for i in range(1,7))+'.')
    o(f"\n**Would raise it:** {c1(c['raise'])}\n\n**Would lower it:** {c1(c['lower'])}"+(f"\n\n**Still open:** {c1(c['open'])}" if c.get('open') else '')+'\n')
ct=tx('06_paper/CLAIM_TABLE.md'); o('# Part 4. Claim by claim\n\n'+demote(ct.split('\n',1)[1],1).strip()+'\n')
o(f'# Part 5. Reports by writers who say they were there, or saw a trace\n\n{len(FP)} reports of hidden knowledge or of a public event (A2 to A4). These matter most, because everything else is hearsay to some degree. The last column gives the ordinary reading noted when the report was entered.\n\n| Report | Class | Work and place | What is told | Claimed wonder | Ordinary reading noted |\n|---|---|---|---|---|---|')
for r in FP: o(f"| {r['attestation_id']} | {r['anomaly_class']} | {r['work']} {cell(r['locator'])} {cell(r['page'])} | {cell(r['title'])}. {cell(r['sequence'])} | {cell(r['asserted_anomaly'])} | {cell(r['ordinary_notes'])} |")
S=[x for x in X if x['record_type']=='source']; N=[x for x in X if x['record_type']!='source']
o(f'\n# Part 6. Records from outside the movement\n\n{len(S)} records. In none of them does the writer say that he saw a wonder; those that mention wonders repeat what others said.\n')
for x in S: o(f"* **{x['id']}** {c1(x['author'])}, {c1(x['title'])}, {c1(x['year_written'] or x['year_printed'])}. Confirms: {c1(x['confirms'])} Does not confirm: {c1(x['does_not_confirm'])} {('['+'link]('+x['url'].split()[0]+')') if x['url'].startswith('http') else ''}")
o(f'\n**Searches that found nothing ({len(N)}).** The kind of silence is given, because an unread archive is not the same as an empty one.\n')
for x in N: o(f"* **{x['id']}** {c1(x['title'])}. {c1(x['negative_type'])}. {c1(x['where'])} {c1(x['result'])}")
o(f"\n# Part 7. The same six conditions applied to other figures\n\n{len(CO)} cases. None meets all six. The sample was chosen by a stated rule and is not a survey of the world, so it cannot support a ranking.\n\n| Case | Figure | Claim | Nearest source | Conditions not met | Main ordinary explanation or counter-evidence |\n|---|---|---|---|---|---|")
for x in CO:
    try: g=', '.join(k[1:] for k in json.loads(x['gates_failed']))
    except Exception: g=x['gates_failed']
    o(f"| {x['id']} | {cell(x['figure'])} | {cell(x['claim'])} | {cell(x['earliest_source'])} | {g} | {cell(x['counter_evidence'])} |")
o('\n# Part 8. The works read, and what their codes mean\n\n| Code | Work | Author | Knew him? | Written | How the date is known | Text used |\n|---|---|---|---|---|---|---|')
for w in WC: o(f"| {w['code']} | [{cell(w['short_title'])}]({w['url'].split()[0]}) | {cell(w['author'])} ({cell(w['author_group'])}) | {cell(w['author_knew_him'])} | {cell(w['date_text'])} | {cell(w['date_basis'])} | {cell(w['text_state'])} |")
o('\n**Copying between the works**\n\n'+demote(tx('05_analysis/copying/README.md').split('\n',1)[1],2).strip()+'\n\n'+demote(tx('05_analysis/hd_sj_parallels.md'),1).strip()+'\n')
o(f'# Part 9. What is still unread ({len(U)} bodies of material)\n\nKW means searched by keyword only; CAT means known from a catalogue only.\n\n| No. | Material | Access from here | Size | Read so far | Why it matters | Chance of changing the findings |\n|---|---|---|---|---|---|---|')
for u in U: o('| '+' | '.join(cell(u[k]) for k in('id','material','access_from_here','extent','coverage_so_far','why_it_matters','chance_of_changing_findings'))+' |')
o('\n**Papers to ask for, most useful first.** Draft letters exist. None has been sent.\n\n| Rank | What | Holder | Why | Online? |\n|---|---|---|---|---|')
for a in ACQ: o(f"| {a['rank']} | {cell(a['what'])} | {cell(a['holder'])} | {cell(a['why_it_matters'])} | {cell(a['online_status_2026_12_28'])} |")
o('\n# Part 10. Errors found in this work, and what was done\n\n| No. | Error | How it was found | Effect | Correction |\n|---|---|---|---|---|')
for e in ERR: o(f"| {e['id']} | {cell(e['error'])} | {cell(e['found_by'])} | {cell(e['effect'])} | {cell(e['correction'])} |")
o('\n# Part 11. Limits to keep in mind\n\n* No archive was visited and no authenticated manuscript of the main works was seen. The texts are modern printings and web editions, some of them read by machine from scans.\n* Several long works were read and coded by a smaller AI model under written rules. Samples were coded a second time by the same kind of system. That is an internal check.\n* The person who planned the coding also judged the cases, and wrote down beforehand that no decisive evidence was expected. That is a bias to test for.\n* The corpus is almost wholly by followers, who had no reason to record failures. Some are recorded even so.')
out=re.sub(r'\n{3,}','\n\n',re.sub(r'\]\(\.\./([^)]+)\)',lambda m:']('+REPO.replace('/tree/','/blob/')+'/'+m[1]+')','\n'.join(L)))+'\n'
open(f'{ROOT}/06_paper/ALL_FINDINGS.md','w',encoding='utf8').write(out)
print(len(out.encode()),'bytes;',len(out.split()),'words;',len(D),'cases;',out.count('\n# '),'parts')
