import glob,datetime,calendar,collections,os
# P(rainy day>=2.5mm within next k days | no rainy day in the preceding n days), Jun16-Sep15, by station group
res=collections.defaultdict(lambda:[0,0])
for f in glob.glob('wx/IN*.dly'):
    ser={}
    for l in open(f):
        if l[17:21]!='PRCP':continue
        y,m=int(l[11:15]),int(l[15:17])
        for d in range(calendar.monthrange(y,m)[1]):
            s=l[21+8*d:29+8*d];x=int(s[:5])
            if x!=-9999 and s[6]==' ':ser[datetime.date(y,m,d+1)]=x
    g='Kutch' if os.path.basename(f)[2:8] in('005120',) else ('Kathiawar' if os.path.basename(f)[2:8] in('005150','005020','005050','005051','005090','005100') else 'Mainland')
    D=datetime.timedelta
    for t in ser:
        if not((t.month,t.day)>=(6,16) and (t.month,t.day)<=(9,15)):continue
        for n in(0,7,14,21):
            p=[ser.get(t-D(i)) for i in range(1,n+1)]
            if None in p or (n and max(p)>=25):continue
            for k in(1,3,7):
                q=[ser.get(t+D(i)) for i in range(k)]
                if None in q:continue
                for G in(g,'All'):
                    res[(G,n,k)][0]+=1;res[(G,n,k)][1]+=max(q)>=25
for k in sorted(res):print(k,res[k][0],round(100*res[k][1]/res[k][0],1))
