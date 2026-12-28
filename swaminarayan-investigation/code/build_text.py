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
