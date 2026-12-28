import re,subprocess,gzip,os,time,csv,datetime,hashlib
B=os.path.join(os.environ.get('WORK','work'),'mukt','')
u=re.findall(r'<loc>([^<]+)',open(B+'sitemap.xml').read())
u=[x for x in u if '/dharmakhyanam/' not in x]
os.makedirs(B+'raw',exist_ok=True)
w=csv.writer(open(B+'manifest.csv','a',newline=''))
for x in u:
    p=B+'raw/'+x.split('/gu/')[1].replace('/','__')+'.html.gz'
    if os.path.exists(p): continue
    r=subprocess.run(['curl','-sS','-L','--retry','2','-m','90','-w','\n%{http_code}',x],capture_output=True)
    b,_,c=r.stdout.rpartition(b'\n')
    gzip.open(p,'wb').write(b)
    w.writerow([datetime.datetime.now(datetime.UTC).isoformat(timespec='seconds'),x,c.decode(),len(b),hashlib.sha256(b).hexdigest()]); time.sleep(0.6)
print('done',len(u))
