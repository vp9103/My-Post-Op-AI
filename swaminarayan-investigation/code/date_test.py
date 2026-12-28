#!/usr/bin/env python3
"""Compare every dated sentence of the decoded books with the dated headings of the Vachanamrut (protocol A15).

Usage: python3 code/date_test.py TEXTROOT
  TEXTROOT/va_dates2.json  headings: serial number, year, month (1=Kartik .. 12=Aso), half, day, place
  TEXTROOT/ch/<book>/*.txt decoded page text with '=== p.NNNN ===' marks (not in the repository: copyright)
Writes 05_analysis/date_test/same_day.csv: every sentence with the same lunar day and the same year as a heading.
The place test is a word search in 250 characters on either side; rows without the word were read by eye
(by_eye.csv). Headings that name the first or second of a doubled month are marked in DOUBLED."""
import re,glob,json,collections,bisect,csv,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=sys.argv[1]
G=str.maketrans('૦૧૨૩૪૫૬૭૮૯','0123456789')
MN={'કાર્તિક':1,'કાર્ત્તિક':1,'કારતક':1,'માગશર':2,'માગસર':2,'માર્ગશીર્ષ':2,'પોષ':3,'મહા':4,'માઘ':4,'માહ':4,'ફાગણ':5,'ફાલ્ગુન':5,'ચૈત્ર':6,'વૈશાખ':7,'જ્યેષ્ઠ':8,'જેઠ':8,'આષાઢ':9,'અષાઢ':9,'શ્રાવણ':10,'ભાદરવ':11,'ભાદ્રપદ':11,'આસો':12,'આશ્વિન':12}
TI={'એકમ':1,'પડવા':1,'પડવો':1,'પ્રતિપદા':1,'બીજ':2,'દ્વિતીયા':2,'ત્રીજ':3,'તૃતીયા':3,'ચોથ':4,'ચતુર્થી':4,'પાંચમ':5,'પંચમી':5,'વસંતપંચમી':5,'છઠ':6,'છઠ્ઠ':6,'ષષ્ઠી':6,'સાતમ':7,'સપ્તમી':7,'આઠમ':8,'અષ્ટમી':8,'નોમ':9,'નવમી':9,'દશમ':10,'દસમ':10,'દશમી':10,'અગિયારસ':11,'અગિયારશ':11,'એકાદશી':11,'બારસ':12,'બારશ':12,'દ્વાદશી':12,'તેરસ':13,'તેરશ':13,'ત્રયોદશી':13,'ચૌદશ':14,'ચૌદસ':14,'ચતુર્દશી':14,'પૂનમ':15,'પુનમ':15,'પૂર્ણિમા':15,'પૂર્ણમાસી':15,'અમાસ':15,'અમાવાસ્યા':15,'અમાવસ્યા':15}
DOUBLED={'076':'first Jeth','077':'second Jeth','163':'second Chaitra'}
PL={'Gadhada':'ગઢડ|ગઢપુર|દુર્ગપુર','Sarangpur':'સારંગપુર','Kariyani':'કારિયાણી','Loya':'લોયા|નાગડકા','Panchala':'પંચાળા','Vadtal':'વડતાલ|વરતાલ|વૃત્તાલ','Ahmedabad':'અમદાવાદ|શ્રીનગર','Aslali':'અશ્લાલી|અસલાલી','Jetalpur':'જેતલપુર'}
A='|'.join(sorted(MN,key=len,reverse=True)); B='|'.join(sorted(TI,key=len,reverse=True))
RX=re.compile(rf'(?<![\u0a80-\u0aff])({A})[ાનીુંે]{{0,3}} ?(?:માસની |માસના |મહિનાની |મહિનાના |માસમાં )?(સુદિ?|શુદિ?|વદિ?|શુક્લ ?(?:પક્ષની|પક્ષના)?|કૃષ્ણ ?(?:પક્ષની|પક્ષના)?)[ -]*(?:(\d{{1,2}})(?!\d)|({B}))')
YR=re.compile(r'(?<!\d)(18[3-8]\d)(?!\d)')
key=collections.defaultdict(list)
for v in json.load(open(f'{T}/va_dates2.json',encoding='utf8')): key[(v['m'],v['pak'],v['day'])].append(v)
n=0; same=0; O=[]
for d in sorted(glob.glob(f'{T}/ch/*')):
    k=os.path.basename(d)
    if k=='kutch_rest': continue
    t=''.join(open(f,encoding='utf8').read()+'\n' for f in sorted(glob.glob(d+'/*.txt'))).translate(G)
    pg=[(m.start(),m[1]) for m in re.finditer(r'=== p?\.?([\d.\-]+) ===',t)]; S=[p[0] for p in pg]
    yr=[(m.start(),int(m[1])) for m in YR.finditer(t)]; Y=[y[0] for y in yr]
    for m in RX.finditer(t):
        n+=1; q=(MN[m[1]],'sud' if m[2][0] in 'સશ' else 'vad',int(m[3]) if m[3] else TI[m[4]])
        if q not in key: continue
        same+=1; c=t[max(0,m.start()-250):m.end()+250]; near={int(x) for x in YR.findall(c)}
        i=bisect.bisect(Y,m.start())-1; ys=near or ({yr[i][1]} if i>=0 else set())
        H=[v for v in key[q] if v['year'] in ys]
        if not H: continue
        ok=any(v['pl'] in PL and re.search(PL[v['pl']],c) for v in H)
        O.append([k,pg[bisect.bisect(S,m.start())-1][1] if S else '?',H[0]['year'],*q,'near the date' if near else 'last year named before it',' '.join(v['n']+(f" ({DOUBLED[v['n']]})" if v['n'] in DOUBLED else '') for v in H),' '.join(sorted({v['pl'] for v in H})),'yes' if ok else 'no'])
with open(f'{ROOT}/05_analysis/date_test/same_day.csv','w',encoding='utf8',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(['book','page','samvat_year','month_from_kartik','half','day','year_read_from','heading_no','heading_place','same_place_word_nearby']); w.writerows(O)
c=collections.Counter(r[-1] for r in O); print(f'{n} dated sentences; {same} on the lunar day of a heading; {len(O)} also in its year; place word found {c["yes"]}, not found {c["no"]}')
