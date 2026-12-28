"""check_extract.py FILE.jsonl TEXTDIR  - verify JSON validity, one chapter record each, quotes present verbatim in text."""
import json,sys,os,glob,re,unicodedata
f,td=sys.argv[1:3]
def norm(s): 
    s=unicodedata.normalize("NFC",s); return re.sub(r"[\s\u200b-\u200d\ufeff]+"," ",s).strip()
txt={os.path.basename(p):norm(open(p,encoding="utf8").read()) for p in glob.glob(td+"/**/*.txt",recursive=True)}
alltxt="\n".join(txt.values()); bad=0;n={} 
seen={}
for i,l in enumerate(open(f,encoding="utf8"),1):
    if not l.strip(): continue
    try:r=json.loads(l)
    except Exception as e: print("LINE",i,"INVALID JSON",e);bad+=1;continue
    n[r.get("type")]=n.get(r.get("type"),0)+1
    if r["type"]=="chapter": k0=(r.get("work",""),r["loc"]); seen[k0]=seen.get(k0,0)+1; continue
    q=norm(r.get("quote",""))
    if not q: print("LINE",i,r.get("loc"),"NO QUOTE");bad+=1
    elif q not in alltxt: print("LINE",i,r.get("loc"),"QUOTE NOT FOUND:",q[:90]);bad+=1
    if r["type"]=="episode":
        for k in ("title","class","proximity","sequence","agent","types"):
            if not r.get(k): print("LINE",i,r.get("loc"),"missing",k);bad+=1
for k,v in seen.items():
    if v>1: print("duplicate chapter record",k,v);bad+=1
print("records",n,"chapters",len(seen),"problems",bad)
