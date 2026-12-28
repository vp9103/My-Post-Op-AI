"""Polite downloader for anirdesh.com core texts (robots.txt allows; 0.6 s between requests).
usage: scrape_anirdesh.py OUTDIR   -> html files + anirdesh_manifest.csv"""
import subprocess, sys, os, time, re, hashlib, csv, datetime
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
B="https://www.anirdesh.com/"
jobs=[(f"bc_{i:03d}.html",B+f"chintamani/index.php?prakaran={i}") for i in range(1,165)]
idx=subprocess.run(["curl","-s",B+"harililamrut/index.php"],capture_output=True,text=True).stdout
pairs=sorted({(int(a),int(b)) for a,b in re.findall(r"kalash=(\d+)&(?:amp;)?vishram=(\d+)",idx)})
jobs+=[(f"hl_{a:02d}_{b:02d}.html",B+f"harililamrut/index.php?kalash={a}&vishram={b}") for a,b in pairs]
vi=subprocess.run(["curl","-s",B+"vachanamrut/index.php"],capture_output=True,text=True).stdout
ns=sorted({int(x) for x in re.findall(r"vachno=(\d+)",vi)})
jobs+=[(f"va_gu_{n:03d}.html",B+f"vachanamrut/index.php?format=gu&vachno={n}") for n in ns]
jobs+=[(f"va_en_{n:03d}.html",B+f"vachanamrut/index.php?format=en&vachno={n}") for n in ns]
print(len(pairs),"harililamrut",len(ns),"vachanamrut",flush=True)
man=open(os.path.join(out,"anirdesh_manifest.csv"),"a",newline="");w=csv.writer(man)
for f,u in jobs:
    p=os.path.join(out,f)
    if os.path.exists(p) and os.path.getsize(p)>5000: continue
    r=subprocess.run(["curl","-sS","-L","--retry","2","-m","60","-o",p,"-w","%{http_code}",u],capture_output=True,text=True)
    b=open(p,"rb").read() if os.path.exists(p) else b""
    w.writerow([datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),u,r.stdout,len(b),hashlib.sha256(b).hexdigest(),f]);man.flush()
    time.sleep(0.6)
print("DONE",len(jobs))
