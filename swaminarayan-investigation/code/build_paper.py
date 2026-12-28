"""Fill 06_paper/PAPER.src.md with numbers from the database and write PAPER.md, .html and .docx (pandoc)."""
import csv,collections,json,os,re,subprocess,sys
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(P);sys.path.insert(0,'code');import recode_agreement
R=lambda p:list(csv.DictReader(open(p,encoding='utf8')));C=collections.Counter
A=R('03_database/csv/attestations.csv');E=R('03_database/csv/events.csv');PS=R('03_database/csv/passages.csv');N=R('03_database/csv/notes.csv');G=R('03_database/csv/generic_claims.csv')
WC={r['code']:r for r in R('03_database/src/work_codes.csv')};ED=R('03_database/src/editions.csv');UN=R('02_census/unread_material.csv');AD=R('03_database/csv/adjudications.csv')
T=R('03_database/csv/case_traces.csv');SD=R('03_database/csv/source_dependencies.csv');X=R('03_database/csv/external_records.csv');V=R('05_analysis/cumulative/version_changes.csv')
K={r['measure']:r['value'] for r in R('05_analysis/cumulative/counts.csv')};F=R('05_analysis/cumulative/filters.csv');L=R('05_analysis/cumulative/leave_one_work_out.csv')
n=lambda x:f'{int(x):,}';pc=lambda a,b:f'{100*a/b:.0f}%'
v={}
v['att']=n(len(A));v['ev_s']=n(K['events, strict rule (lower bound)']);v['ev_p']=n(K['events, permissive rule (upper bound)'])
for k,s in(('s','strict'),('p','permissive')):
    for a,b in(('sw','Swaminarayan'),('di','disciple'),('in','experience attributed to his influence'),('ot','other being or person')): v[f'ag_{k}_{a}']=n(K[f'events by agent, {s}: {b}'])
v['generic']=n(len(G));v['one_work']=n(K['events told by one work only']);v['one_work_pc']=pc(int(K['events told by one work only']),len(E));v['two_works']=n(K['events told by two or more works']);v['three_works']=n(K['events told by three or more works'])
for i in range(5): v[f'c_a{i}']=n(K[f'events by class in earliest work A{i}'])
for i in range(1,6): v[f'b_p{i}']=n(K[f'events by best proximity P{i}'])
v['b_p67']=n(int(K['events by best proximity P6'])+int(K['events by best proximity P7']))
v['named_w']=n(K['events with at least one named person in a witness role'])
_fp=R('05_analysis/cumulative/first_person_reports.csv')
for c in('2','3'): v['fp_a'+c]=n(len({r['event_id'] for r in _fp if r['anomaly_class']=='A'+c}))
v['f_a34'],v['f_p1'],v['f_a4'],v['f_early']=[n(F[i]['events left']) for i in range(1,5)]
v['passages']=n(len(PS));v['zero']=n(sum(p['zero_findings']=='yes' for p in PS));v['quotes']=n(len(A)+len(N)+len(G))
rd=[w for w in WC if any(p['work']==w for p in PS)];v['works_read']=str(len(rd)-('KL' in rd));v['unread_n']=str(sum(not r['coverage_so_far'].startswith(('READ in full','READ-OCR')) for r in UN))
v['one_pub']=n(K['attestations read in editions of one modern publisher']);v['one_pub_ev']=n(K["events known only through that publisher's editions"]);v['top3']=K['share of attestations in the three largest works'];v['excl']=str(len(R('03_database/src/excluded_reports.csv')));v['late_only']=n(K['events first appearing only in later works'])
top=max(L,key=lambda r:int(r['events lost without it']));v['loo_max']=n(top['events lost without it']);v['loo_w']=WC[top['work']]['short_title']
d=C(r['versions_disagree'] for r in V);v['t2_yes']=n(d['yes']);v['t2_pc']=pc(d['yes'],d['yes']+d['no'])
d=C(r['direction_of_wonder_later_vs_earliest'] for r in V);v['t3_st'],v['t3_we'],v['t3_sa'],v['t3_mi']=[n(d[k]) for k in('stronger','weaker','same','mixed')]
S=[r for r in V if r['second_reading_disagree']];kp=recode_agreement.kappa
v['sr_n']=str(len(S));v['k1']=f"{kp([(r['versions_disagree'],r['second_reading_disagree']) for r in S])[2]:.2f}";v['k2']=f"{kp([(r['direction_of_wonder_later_vs_earliest'],r['second_reading_direction']) for r in S])[2]:.2f}"
d=C(r['second_reading_direction'] for r in S);v['sr_st'],v['sr_we']=str(d['stronger']),str(d['weaker'])
import growth
gr=growth.run();q=gr['earliest vs latest version'];v['gr_up'],v['gr_dn'],v['gr_sa'],v['gr_n']=n(q['up']),n(q['down']),n(q['same']),n(sum(q.values()))
q=gr['earliest vs strongest later version'];v['gs_up'],v['gs_dn']=n(q['up']),n(q['down'])
lab=R('08_validation/dedupe_hand_labels.csv');s=lambda x:x.strip().lower().startswith('same');h=[(s(r['hand_label_strict_rule']),s(r['final_grouping'])) for r in lab];tp=sum(a and b for a,b in h)
v['lab_n']=str(len(h));v['lab_p']=pc(tp,sum(b for _,b in h));v['lab_r']=pc(tp,sum(a for a,_ in h))
c=C(r['state'] for r in SD);v['dep_n']=str(len(SD));v['dep_u']=str(c['unknown']);v['dep_p']=str(c['partly dependent']+c['dependent']);v['dep_i']={1:'one'}.get(c['independent'],str(c['independent']))
c=C(r['outcome_type'] for r in T);v['tr_n']=str(len(T));v['tr_abs']=str(c['searched and absent']);v['tr_inacc']=str(c['inaccessible archive']);v['tr_inf']={2:'two'}.get(c['informative absence'],str(c['informative absence']))
v['extn_n']=str(sum(x['id'].startswith('EXTN') for x in X));v['ext_n']=str(sum(not x['id'].startswith('EXTN') for x in X))
tag=C(t for r in N for t in set(r['tags'].split(';')))
for a,b in(('doubt','doubt'),('acc','accusation'),('fail','failure'),('ill','illness'),('ref','refusal')): v['n_'+a]=n(tag[b])
v['t6']=f"{int(K['events by best proximity P1'])} of {len(E):,} ({100*int(K['events by best proximity P1'])/len(E):.1f}%)"
v['ev_year']=n(K['events with a year']);v['ev_day']=n(K['events with an exact computed day'])
q=recode_agreement.run()
v['second_text']=f"Fifty-nine reports drawn at random (seed recorded) were coded again by a second reader who saw the original wording and not the first codes. The two agreed on the kind of claim in {q['class'][0]} of {q['class'][1]} (kappa {q['class'][2]:.2f}) and on whether the author was present or saw a trace in {q['author_present_or_saw_trace'][0]} of {q['author_present_or_saw_trace'][1]}. They agreed less on how an absent author knew ({q['proximity'][0]} of {q['proximity'][1]}, kappa {q['proximity'][2]:.2f}). The second reader placed {q['a4_second']} reports in class A4 against {q['a4_first']}."
v['second_short']=f"The second reader agreed on the kind of claim in {q['class'][0]} of {q['class'][1]} reports, but both readers are models of one family."
# coverage
o=['| Work | Author | Written | Units read | Units with no report | Reports |','|---|---|---|---|---|---|']
unit={'BC':'chapters','SJ':'chapters','VA':'discourses','PP':'chapters','HS':'chapters','HV':'chapters','AC':'poem','HLK':'chapters'}
for w in sorted(rd,key=lambda w:(int(WC[w]['ce_from']),w)):
    p=[x for x in PS if x['work']==w];o.append(f"| {WC[w]['short_title']} ({w}) | {WC[w]['author']} | {WC[w]['date_text']} | {len(p)} {unit.get(w,'page blocks')} | {sum(x['zero_findings']=='yes' for x in p)} | {sum(a['work']==w for a in A)} |")
v['coverage_table']='\n'.join(o)+f"\n\nEach work was read from its first to its last page in the edition named in `03_database/src/editions.csv`. A page block is about 28,000 characters."
miss={'D01':'A named examiner, breathing tested, duration, wounds described','D02':"The test in Muktanand's own words",'D03':'(no physical wonder claimed)','D04':'The hour at both places by one clock','D05':'One sample tasted by two people, or twice at one spot','D06':'Who felt for pulse and breath, and for how long','D07':'Any observer of the breathing','D08':'A test of death','D09':'Substance, dose and an unaffected witness','D10':'A record of the prediction before the return','D11':'The hands on the next day, the heat and the time of contact','D12':'Dates and numbers of deaths','D13':'A hearer outside the family, and the state of the sky','D14':'A date that fits the appointment','D15':'A full search before the trance, a watch during it','D16':'Someone watching the plate','D17':'An outside witness; the place where he was at that hour','D18':'An examination; a physician\'s notes','D19':'Heart sounds, breath, duration','D20':'The skin afterwards','D21':'A dated note made before a death','D22':'A check of what the man already knew','D23':'A second place of observation','D24':'Another witness on board','D25':'Date, season, length of the dry spell, and the times it did not rain','D26':'The dated note itself, and when the messenger spoke','D27':'The warning, on paper older than the shock','D28':'Anyone who saw him go in; his state on waking; a possible date','D29':'A witness at the northern end; the hour at both places','D30':'The weight, look and stone of the fruit; a second eater','D31':'How the author knew: a clock, a second guest who agrees','D32':'Breath and pulse tested over hours before the return','D33':'A letter that names the year, older than the locusts and the comet; grain weighed before and after','D34':'Words about the death on paper before a messenger came; the hour of death','D35':'A traveller who is told the details before he speaks; somebody at his side who notes the day','D36':'A question to family and village before the digging: who knew of it?','D37':'People in both towns who saw him that day and compared notes; the first copy of the heading','D38':'A dated almanac forecast for that night and a report from that night'}
sh=lambda s:re.split(r' \(|;|, plausible',s)[0].strip()
o=['| Case | Occasion | The wonder | Missing observation |','|---|---|---|---|']+[f"| {r['case_id']} {r['title']} | {sh(r['occasion_status'])} | {sh(r['anomaly_status'])} | {miss[r['case_id']]} |" for r in AD]
v['case_table']='\n'.join(o)+f'\n\nAll {len(AD)} cases fail the fifth condition or leave it open, because at least one ordinary explanation with real support fits what is recorded.'
g5=C(r['gate5_alternatives'].split()[0].strip('.,;:').lower() for r in AD);assert not g5.get('pass'),g5
AQ=R('07_acquisition/acquisition_list.csv')[:8]
v['gaps']='\n'.join(['| Rank | Material | Holder | Which way it could move the answer |','|---|---|---|---|']+[f"| {r['rank']} | {r['what']} | {r['holder']} | {r['could_move_the_answer']} |" for r in AQ])+'\n\nThe full list of '+str(len(R('07_acquisition/acquisition_list.csv')))+', with shelf marks where they were verified, is in `07_acquisition/`. Draft letters are there too. None has been sent.'
t=open('06_paper/PAPER.src.md',encoding='utf8').read();used=set(re.findall(r'{{(\w+)}}',t));assert used<=set(v),used-set(v)
t=re.sub(r'{{(\w+)}}',lambda m:v[m[1]],t);open('06_paper/PAPER.md','w',encoding='utf8').write(t)
json.dump(v,open('06_paper/paper_numbers.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(t.split()),'words; unused',set(v)-used)
# html and docx
css='''body{max-width:46rem;margin:2rem auto;padding:0 1rem;font:17px/1.6 Georgia,"Noto Serif Gujarati",serif;color:#1c1c1c;background:#fff}
h1,h2,h3{font-family:system-ui,sans-serif;line-height:1.25}h2{margin-top:2.4rem;border-bottom:1px solid #ddd;padding-bottom:.2rem}
table{border-collapse:collapse;width:100%;font:14px/1.45 system-ui,"Noto Sans Gujarati",sans-serif;margin:1rem 0}td,th{border:1px solid #ddd;padding:.35rem .5rem;text-align:left;vertical-align:top}th{background:#f4f4f2}
a{color:#0b57a4}code{font-size:.88em}@media(prefers-color-scheme:dark){body{background:#161616;color:#e6e6e6}th{background:#242424}td,th{border-color:#3a3a3a}h2{border-color:#3a3a3a}a{color:#8bbcf0}}'''
open('06_paper/paper.css','w').write(css)
for out,extra in(('PAPER.html',['--standalone','--embed-resources','--css','06_paper/paper.css','--toc','--toc-depth=2','--metadata','pagetitle=Did Swaminarayan perform an act beyond the known limits of nature?']),('PAPER.docx',[])):
    subprocess.run(['pandoc','06_paper/PAPER.md','-f','gfm','-o','06_paper/'+out,*extra],check=True)
os.remove('06_paper/paper.css')
def docx_tables(path):
    """Give every table the full text width, columns wide enough for their longest word, the rest shared by amount of text."""
    import docx
    from docx.shared import Emu,Mm,Pt
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    d=docx.Document(path);sec=d.sections[0];sec.page_width,sec.page_height=Mm(210),Mm(297);sec.left_margin=sec.right_margin=sec.top_margin=sec.bottom_margin=Mm(22);full=sec.page_width-sec.left_margin-sec.right_margin
    for t in d.tables:
        n=len(t.columns);cells=[[c.text for c in r.cells] for r in t.rows]
        word=[max(max((len(w) for w in re.split(r'[\s\-/]+',r[i])),default=1) for r in cells)+1.5 for i in range(n)]
        text=[(sum(len(r[i]) for r in cells)/len(cells))**.5 for i in range(n)]
        room=max(0,92-sum(word));w=[word[i]+room*text[i]/sum(text) for i in range(n)];w=[int(full*x/sum(w)) for x in w]
        t.autofit=False;pr=t._tbl.tblPr
        for e in pr.findall(qn('w:tblW')): pr.remove(e)
        e=OxmlElement('w:tblW');e.set(qn('w:type'),'dxa');e.set(qn('w:w'),str(int(full/635)));pr.append(e)
        for i,g in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))): g.set(qn('w:w'),str(int(w[i]/635)))
        for r in t.rows:
            for i,c in enumerate(r.cells):
                c.width=Emu(w[i])
                for p in c.paragraphs:
                    for u in p.runs: u.font.size=Pt(9)
    d.save(path)
docx_tables('06_paper/PAPER.docx')
