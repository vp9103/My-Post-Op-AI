"""Polite downloader: vedic.study (robots: Allow /, Content-Signal ai-input=yes) and swaminarayan.faith chapter pages.
usage: scrape_sj.py OUTDIR"""
import subprocess, sys, os, time, re, hashlib, csv, datetime, gzip
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def sm(k): 
    x=subprocess.run(["curl","-s",f"https://vedic.study/sitemaps/scriptures~{k}.xml"],capture_output=True,text=True).stdout
    return re.findall(r"<loc>([^<]+)",x)
jobs=[]
cant=[u for u in sm("satsangi-jeevan~gu") if u.count("/")>=7 and "chapter" in u]
for u in cant:
    p=u.split("/")[-1]; jobs.append(("sjgu_"+p,u))
    m=re.match(r"canto-(\d)-chapter-(\d+)",p)
    if m: jobs.append(("sjen_"+p,f"https://www.swaminarayan.faith/scriptures/en/satsangi-jeevan/prakran-{m[1]}/{m[2]}"))
for k in ("nishkulanand-kavya","muktanand-kavya"):
    for u in sm(k+"~gu"): 
        t=u.split("/gu/")[1].replace("/","__"); jobs.append((k[:4]+"_"+t,u))
want=[j for j in jobs if not j[0].startswith("nish_") or any(s in j[0] for s in ("purushottam-prakash","shri-hari-vicharanam","hari-smruti","avatar-chintamani"))]
want=[j for j in want if not j[0].startswith("mukt_") or any(s in j[0] for s in ("dharmakhyanam","uddhav-gita","satsang-shiromani","panchratnam"))]
print(len(jobs),"known;",len(want),"wanted",flush=True)
man=open(os.path.join(out,"sj_manifest.csv"),"a",newline="");w=csv.writer(man)
for f,u in want:
    p=os.path.join(out,f+".html.gz")
    if os.path.exists(p) and os.path.getsize(p)>2000: continue
    r=subprocess.run(["curl","-sS","-L","--retry","2","-m","90","-w","\n%{http_code}",u],capture_output=True)
    b,_,code=r.stdout.rpartition(b"\n")
    with gzip.open(p,"wb") as g: g.write(b)
    w.writerow([datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),u,code.decode(),len(b),hashlib.sha256(b).hexdigest(),f]);man.flush()
    time.sleep(0.7)
print("DONE",len(want))
