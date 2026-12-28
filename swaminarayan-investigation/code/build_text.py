"""Turn downloaded pages into plain numbered text. usage: build_text.py RAWDIR OUTDIR"""
import re,json,glob,os,sys,gzip
from bs4 import BeautifulSoup
raw,out=sys.argv[1:3]
def cache(f):
    s=open(f,encoding='utf8').read(); m=re.search(r'var initialCache = (".*?");\s*</script>',s,re.S)
    return json.loads(json.loads(m.group(1))) if m else None
os.makedirs(out+"/bc",exist_ok=True); n=0; ch=0
for f in sorted(glob.glob(raw+"/an/bc_*.html")):
    d=cache(f)
    if not d: print("no cache",f); continue
    b=BeautifulSoup(d['gujarati'],'lxml'); lines=[]; cur=[]
    for p in b.find_all('p'):
        num=p.find(class_='verse-number'); nt=num.get_text(strip=True) if num else None
        if num: num.extract()
        t=re.sub(r'\s+',' ',p.get_text(' ',strip=True))
        if not t and not nt: continue
        cur.append(t)
        if nt: lines.append(f"[{nt}] "+" / ".join(cur)); cur=[]
    if cur: lines.append("[-] "+" / ".join(cur))
    i=int(re.search(r'bc_(\d+)',f)[1]); t=f"# Bhaktachintamani prakaran {i} : {d.get('title_gu','')}\n"+"\n".join(lines)+"\n"
    open(f"{out}/bc/bc_{i:03d}.txt","w",encoding="utf8").write(t); n+=1; ch+=len(t)
print("bc",n,"chars",ch)
# --- Harililamrut and Vachanamrut -------------------------------------------------
GD=str.maketrans("૦૧૨૩૪૫૬૭૮૯","0123456789")
def soup(f):
    s=BeautifulSoup(open(f,encoding='utf8',errors='replace').read(),'lxml')
    for x in s(['script','style','noscript']): x.decompose()
    return s
def sq(e): return re.sub(r'\s+',' ',e.get_text(' ',strip=True))
os.makedirs(out+"/hl",exist_ok=True); n=ch=0
for f in sorted(glob.glob(raw+"/an/hl_*.html")):
    a=soup(f).find(id='reading_area')
    if a is None: print("no reading_area",f); continue
    L=[];cur=[]
    for p in a.find_all('p'):
        t=sq(p)
        if not t: continue
        cur.append(t); m=re.search(r'([૦-૯]+)$',t)
        if m and 'line' in (p.get('class') or []): L.append(f"[{m[1].translate(GD)}] "+" / ".join(cur)); cur=[]
    if cur: L.append("[-] "+" / ".join(cur))
    k=re.search(r'hl_(\d+)_(\d+)',f); t=f"# Harililamrut kalash {int(k[1])} vishram {int(k[2])}\n"+"\n".join(L)+"\n"
    open(f"{out}/hl/hl_{k[1]}_{k[2]}.txt","w",encoding="utf8").write(t); n+=1; ch+=len(t)
print("hl",n,"chars",ch)
for lang in("gu","en"):
    os.makedirs(f"{out}/va_{lang}",exist_ok=True); n=ch=0
    for f in sorted(glob.glob(f"{raw}/an/va_{lang}_*.html")):
        s=soup(f); a=s.find(id='content') or s.find(id='vach_wrap')
        if a is None: print("no content",f); continue
        L=[sq(e) for e in a.find_all(['h1','h2','h3','h4','p','li']) if sq(e)]
        i=re.search(r'_(\d+)\.html',f)[1]; t=f"# Vachanamrut {lang} serial {int(i)} (anirdesh.com numbering)\n"+"\n".join(L)+"\n"
        open(f"{out}/va_{lang}/va_{i}.txt","w",encoding="utf8").write(t); n+=1; ch+=len(t)
    print("va",lang,n,"chars",ch)
