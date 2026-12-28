"""Satsangijivan cantos 4, 5 and mahatmya, English (swaminarayan.faith uses irregular paths). usage: scrape_sj45.py RAWSJ"""
import subprocess,sys,os,time,csv,datetime,gzip,hashlib
out=sys.argv[1]; w=csv.writer(open(out+"/sj45_manifest.csv","a",newline=""))
for lab,path,n in(("canto-4","Prakran%204",73),("canto-5","Prakran-5",70),("mahatmya","mahatmya-1",9)):
    for i in range(1,n+1):
        p=f"{out}/sjenB_{lab}-chapter-{i}.html.gz"; u=f"https://www.swaminarayan.faith/scriptures/en/satsangi-jeevan/{path}/{i}"
        if os.path.exists(p): continue
        r=subprocess.run(["curl","-sS","-L","--retry","2","-m","90","-w","\n%{http_code}",u],capture_output=True); b,_,c=r.stdout.rpartition(b"\n")
        if c==b"200":
            with gzip.open(p,"wb") as g: g.write(b)
        w.writerow([datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),u,c.decode(),len(b),hashlib.sha256(b).hexdigest(),p]); print(lab,i,c.decode(),len(b),flush=True); time.sleep(0.6)
