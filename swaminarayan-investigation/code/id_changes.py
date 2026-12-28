"""Report event numbers that changed between a committed version and the current build (an event takes the number of its earliest telling).
Usage: python3 code/id_changes.py [git revision, default HEAD]   -> appends to 03_database/src/event_id_changes.csv"""
import csv,io,os,subprocess,sys,datetime
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(P)
rev=sys.argv[1] if len(sys.argv)>1 else 'HEAD';f='03_database/csv/attestations.csv';o='03_database/src/event_id_changes.csv'
rd=lambda t:{r['attestation_id']:(r['event_id'],r['event_id_permissive']) for r in csv.DictReader(io.StringIO(t))}
old=rd(subprocess.run(['git','show',f'{rev}:./{f}'],capture_output=True,text=True,check=True).stdout);new=rd(open(f,encoding='utf8').read())
ch={}
for a,(e,p) in old.items():
    if a in new:
        for x,y,k in((e,new[a][0],'strict'),(p,new[a][1],'permissive')):
            if x!=y: ch.setdefault((x,k),set()).add(y)
seen=set(tuple(r[1:]) for r in csv.reader(open(o,encoding='utf8'))) if os.path.exists(o) else set();first=not seen
w=csv.writer(open(o,'a',newline='',encoding='utf8'),lineterminator='\n')
if first: w.writerow(['utc_date','old_id','rule','new_id'])
n=0
for (x,k),ys in sorted(ch.items()):
    r=(x,k,';'.join(sorted(ys)))
    if r not in seen: w.writerow([datetime.datetime.now(datetime.timezone.utc).date(),*r]);n+=1
print(n,'changed event numbers recorded')
