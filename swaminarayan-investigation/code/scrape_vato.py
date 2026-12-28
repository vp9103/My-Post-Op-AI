"""Polite downloader for Swamini Vato (Gunatitanand Swami) from anirdesh.com, 10 talks per page, Gujarati+English.
usage: scrape_vato.py RAWDIR OUTDIR"""
import subprocess,sys,os,time,re,csv,datetime,hashlib
from bs4 import BeautifulSoup
raw,out=sys.argv[1:3]; os.makedirs(raw,exist_ok=True); os.makedirs(out,exist_ok=True)
man=csv.writer(open(raw+"/vato_manifest.csv","w")); man.writerow("utc url bytes sha256 file".split())
def sq(t): return re.sub(r"\s+"," ",t).strip()
for p in range(1,8):
    beg=1; prev=None; L=[]
    while beg<800:
        u=f"https://www.anirdesh.com/vato/index.php?by=prakaran&prakaran={p}&sortby=prakaran&beg={beg}&increment=10&lang=gu"
        f=f"{raw}/v_{p}_{beg:03d}.html"
        if not os.path.exists(f): subprocess.run(["curl","-s","--retry","3","-o",f,u]); time.sleep(0.7)
        b=open(f,"rb").read(); man.writerow([datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),u,len(b),hashlib.sha256(b).hexdigest(),f])
        s=BeautifulSoup(b.decode("utf8","replace"),"lxml").find(id="vato_body"); t=sq(s.get_text(" ")) if s else ""
        if len(t)<60 or t==prev: break
        prev=t; L.append(f"## {p}/{beg}-{beg+9}\n"+"\n".join(sq(x) for x in s.get_text("\n").split("\n") if sq(x))); beg+=10
    open(f"{out}/sv_{p}.txt","w").write("\n".join(L)); print(p,beg,sum(map(len,L)),flush=True)
