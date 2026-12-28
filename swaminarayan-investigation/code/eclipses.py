#!/usr/bin/env python3
"""Eclipses that could be seen from Gujarat, 1781-1870, with PyEphem (VSOP87 Sun, ELP-type Moon).

Usage: python3 code/eclipses.py > 05_analysis/eclipses/visible.csv
Lunar: the Moon's distance from the axis of the Earth's shadow against the umbral radius (Danjon enlargement 1.02).
Solar: topocentric separation of Sun and Moon at the place, minute by minute.
Local mean time = UT + longitude/15. Delta T is PyEphem's own model (about 10-15 s in these years; no effect here)."""
import ephem,math,csv,sys
PL={'Gadhada':(21.97,71.58),'Vadodara':(22.30,73.19),'Bhuj':(23.25,69.67)}
def obs(p,d):
    o=ephem.Observer(); o.lat,o.lon=str(PL[p][0]),str(PL[p][1]); o.pressure=0; o.date=d; return o
AU=149597870.7; RE=6378.14
def lun(d):
    s,m=ephem.Sun(d),ephem.Moon(d); dm=m.earth_distance*AU; ds=s.earth_distance*AU
    ps,pm=math.asin(RE/ds),math.asin(RE/dm); ss,sm=math.asin(695700/ds),math.asin(1737.4/dm)
    u=1.02*(pm+ps-ss); pe=1.02*(pm+ps+ss)
    sep=ephem.separation((m.g_ra,m.g_dec),(s.g_ra+math.pi,-s.g_dec)); return (u+sm-sep)/(2*sm),(pe+sm-sep)/(2*sm)
def alt(p,d,b):
    o=obs(p,d); x=b(o); return math.degrees(x.alt)
def hm(p,d):
    t=ephem.Date(d+PL[p][1]/360.).tuple(); return f'{t[0]}-{t[1]:02d}-{t[2]:02d} {t[3]:02d}:{t[4]:02d}'
w=csv.writer(sys.stdout,lineterminator='\n'); w.writerow('kind,date_local_max,magnitude,place,begins_local,ends_local,seen,altitude_at_max'.split(','))
MIN=1/1440.
d=ephem.Date('1781/1/1'); end=ephem.Date('1870/1/1')
while d<end:
    f=ephem.next_full_moon(d); d=ephem.Date(f+1)
    T=[f+k*2*MIN for k in range(-120,121)]; M=[lun(t) for t in T]; k=max(range(len(T)),key=lambda i:M[i][0]); mu,mp=M[k]
    if mp<0.3: continue
    kind='lunar total' if mu>=1 else 'lunar partial' if mu>0 else 'lunar penumbral'
    U=[t for t,m in zip(T,M) if m[0]>0] or [t for t,m in zip(T,M) if m[1]>0]
    for p in ('Gadhada','Vadodara'):
        A=[alt(p,t,ephem.Moon)>-0.5 for t in U]; s='whole' if all(A) else 'part' if any(A) else 'below horizon'
        w.writerow([kind,hm(p,T[k]),f'{mu if mu>0 else mp:.2f}',p,hm(p,U[0])[11:],hm(p,U[-1])[11:],s,f'{alt(p,T[k],ephem.Moon):.0f}'])
d=ephem.Date('1781/1/1')
while d<end:
    n=ephem.next_new_moon(d); d=ephem.Date(n+1)
    if abs(math.degrees(ephem.Ecliptic(ephem.Moon(n),epoch=n).lat))>1.7: continue
    for p in ('Gadhada','Vadodara'):
        B=[]
        for k in range(-200,201):
            t=n+k*2*MIN; o=obs(p,t); s,m=ephem.Sun(o),ephem.Moon(o)
            if s.alt<-0.01: continue
            sep=ephem.separation((s.az,s.alt),(m.az,m.alt)); rs,rm=s.radius,m.radius; mg=(rs+rm-sep)/(2*rs)
            if mg>0: B.append((mg,t,math.degrees(s.alt)))
        if B:
            g=max(B); w.writerow(['solar',hm(p,g[1]),f'{g[0]:.2f}',p,hm(p,B[0][1])[11:],hm(p,B[-1][1])[11:],'seen',f'{g[2]:.0f}'])
