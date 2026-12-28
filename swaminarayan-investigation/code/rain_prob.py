"""Daily rain probability from NOAA GHCN-Daily gauge records (PRCP, tenths of mm). Input: wx/*.dly wx/st.txt. Output: rain_probability_ghcn.csv, rain_by_halfmonth.csv
wet = PRCP>=0.1mm ; IMD rainy day = >=2.5 mm ; heavy = >=25 mm. Quality-flagged values dropped. Months with >5 missing days dropped."""
import glob,os,csv,calendar,collections
names={l[:11]:(l[12:20].strip(),l[21:30].strip(),l[41:71].strip()) for l in open('wx/st.txt') if l.startswith('IN')}
rows=[];half=[];roll=[]
alld=collections.defaultdict(lambda:[0,0,0,0])
for f in sorted(glob.glob('wx/IN*.dly')):
    sid=os.path.basename(f)[:-4]
    if os.path.getsize(f)<5000 or sid not in names: continue
    M=collections.defaultdict(lambda:[0,0,0,0]);H=collections.defaultdict(lambda:[0,0,0,0]);yrs=set();ser={}
    for l in open(f):
        if l[17:21]!='PRCP': continue
        y,m=int(l[11:15]),int(l[15:17]);n=calendar.monthrange(y,m)[1];v=[]
        for d in range(n):
            s=l[21+8*d:29+8*d];x=int(s[:5]);q=s[6]
            v.append(None if x==-9999 or q!=' ' else x)
        if sum(a is None for a in v)>5: continue
        yrs.add(y)
        for d,a in enumerate(v):
            if a is None: continue
            ser[(y,m,d+1)]=a
            for T,k in((M,m),(H,(m,1 if d<15 else 2)),(alld,m)):
                T[k][0]+=1;T[k][1]+=a>=1;T[k][2]+=a>=25;T[k][3]+=a>=250
    nm=names[sid]
    for m in range(1,13):
        t=M[m]
        if t[0]>300: rows.append([sid,nm[2],nm[0],nm[1],min(yrs),max(yrs),len(yrs),m,t[0],*(round(100*t[i]/t[0],1) for i in(1,2,3))])
    for k in sorted(H):
        t=H[k]
        if t[0]>150: half.append([sid,nm[2],k[0],'1-15' if k[1]==1 else '16-end',t[0],*(round(100*t[i]/t[0],1) for i in(1,2,3))])
    # P(at least one rainy day >=2.5mm in a following 3-day / 7-day window) by month of start
    import datetime
    for w in(3,7):
        c=collections.defaultdict(lambda:[0,0])
        for (y,m,d) in ser:
            b=datetime.date(y,m,d);z=[ser.get(((b+datetime.timedelta(i)).year,(b+datetime.timedelta(i)).month,(b+datetime.timedelta(i)).day)) for i in range(w)]
            if None in z: continue
            c[m][0]+=1;c[m][1]+=max(z)>=25
        roll.append([nm[2],w]+[round(100*c[m][1]/c[m][0]) if c[m][0]>300 else '' for m in range(1,13)])
w=csv.writer(open('rain_probability_ghcn.csv','w'));w.writerow('station_id,name,lat,lon,first_year,last_year,years,month,n_days,pct_any_rain_ge0.1mm,pct_rainy_day_ge2.5mm,pct_ge25mm'.split(','));w.writerows(rows)
w=csv.writer(open('rain_by_halfmonth.csv','w'));w.writerow('station_id,name,month,half,n_days,pct_ge0.1mm,pct_ge2.5mm,pct_ge25mm'.split(','));w.writerows(half)
print('IMD-rainy-day (>=2.5mm) % by month');T=collections.defaultdict(dict);Y={}
for r in rows: T[r[1]][r[7]]=(r[9],r[10],r[11]);Y[r[1]]=(r[4],r[5],r[6])
for n in T: print(n[:14].ljust(15),Y[n],' '.join(f"{T[n].get(m,('','','')) [1]:>5}" for m in range(1,13)))
print('any rain >=0.1mm');
for n in T: print(n[:14].ljust(15),' '.join(f"{T[n].get(m,('','','')) [0]:>5}" for m in range(1,13)))
print('POOLED',{m:(alld[m][0],*(round(100*alld[m][i]/alld[m][0],1) for i in(1,2,3))) for m in range(1,13)})
print('window P>=1 rainy day'); [print(r) for r in roll]
print('half-month'); [print(r[1],r[2],r[3],r[4],r[5:]) for r in half if r[2] in(6,9,10) and r[1] in('GADHADA','RAJKOT','BHUJ            OBSY SR','JUNAGADH','AHMADABAD')]
