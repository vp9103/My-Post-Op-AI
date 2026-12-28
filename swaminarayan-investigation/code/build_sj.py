"""build_sj.py RAWSJ OUT : per chapter  OUT/sj_en/*.txt (English, Bhuj transl.), OUT/sj_sa/*.txt
(Sanskrit mula 'SA', Gujarati translation 'GU'; line index = order on page). Other vedic.study kavyas -> OUT/vs/*.txt
Mula lines are recognised as the Devanagari lines directly followed by their IAST transliteration."""
import sys,gzip,re,glob,os
from htmltext import blocks
raw,out=sys.argv[1:3]
for d in("sj_en","sj_sa","vs"): os.makedirs(f"{out}/{d}",exist_ok=True)
DEV=re.compile(r"[\u0900-\u097f]"); GUJ=re.compile(r"[\u0a80-\u0aff]"); IAST=re.compile(r"[a-zāīūṛṣṇṭḍśñṃḥṅ]{3}")
def isia(x): return bool(IAST.search(x)) and not DEV.search(x) and not GUJ.search(x) and not re.match(r"^(Commentaries|Compare|Sanskrit|Verse|Previous|Next)",x)
def rd(f): return blocks(gzip.open(f).read().decode("utf8","replace"))
n=[0,0,0]
for f in sorted(glob.glob(raw+"/sjen_*.gz")+glob.glob(raw+"/sjenB_*.gz")):
    m=re.search(r"canto-(\d)-chapter-(\d+)",f) or re.search(r"(m)ahatmya-chapter-(\d+)",f)
    if not m: continue
    m=[None,m[1].upper(),m[2]]; b=rd(f)
    if any(x.startswith("404 - File") for x in b[:4]): continue
    i=max([k for k,x in enumerate(b[:25]) if x=="English" or re.match(r"(?i)chapter\s*-?\s*\d+$",x)] or [7]); t=[]
    for x in b[i+1:]:
        if re.match(r"^(- - -|Shree Swaminarayan Temple Bhuj)",x) or x in("Previous","Next"): break
        t.append(x)
    open(f"{out}/sj_en/sj_{m[1]}_{int(m[2]):02d}.txt","w",encoding="utf8").write(f"# Satsangijivan {m[1]}.{int(m[2])} (English, Bhuj Mandir translation)\n"+"\n".join(t)+"\n"); n[0]+=1
def parse(b):
    L=[]; k=0
    while k<len(b):
        if isia(b[k]) and k and DEV.search(b[k-1]):
            j=k-1; sa=[]
            while j>=0 and DEV.search(b[j]) and not GUJ.search(b[j]) and not re.match(r"^॥",b[j]) and len(sa)<8: sa.insert(0,b[j]); j-=1
            e=k
            while e<len(b) and isia(b[e]): e+=1
            sa=sa[-(e-k):]   # as many Devanagari lines as transliterated lines
            g=[]
            while e<len(b) and b[e] not in("Commentaries","Compare") and not DEV.search(b[e]) and not isia(b[e]): g.append(b[e]); e+=1
            L.append("SA: "+" / ".join(sa)); 
            if g: L.append("GU: "+" ".join(x for x in g if GUJ.search(x) and len(x)>3))
            k=e
        else: k+=1
    return L
for f in sorted(glob.glob(raw+"/sjgu_*.gz")):
    m=re.search(r"(canto-(\d)|mahatmya)-chapter-(\d+)",f)
    if not m: continue
    key=f"{m[2] or 'M'}_{int(m[3]):02d}"; L=parse(rd(f))
    open(f"{out}/sj_sa/sj_{key}.txt","w",encoding="utf8").write(f"# Satsangijivan {key.replace('_','.')} (Sanskrit mula / modern Gujarati translation, vedic.study)\n"+"\n".join(L)+"\n"); n[1]+=1
for f in sorted(glob.glob(raw+"/nish_*.gz")+glob.glob(raw+"/mukt_*.gz")):
    b=rd(f); o=os.path.basename(f).replace(".html.gz",""); L=[x for x in b if (GUJ.search(x) or DEV.search(x)) and len(x)>6]
    open(f"{out}/vs/{o}.txt","w",encoding="utf8").write("\n".join(L)+"\n"); n[2]+=1
print("english",n[0],"sanskrit",n[1],"kavya",n[2])
