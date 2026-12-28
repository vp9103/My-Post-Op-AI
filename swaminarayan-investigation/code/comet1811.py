#!/usr/bin/env python3
"""Where the Great Comet of 1811 (C/1811 F1) stood in the sky of Gadhada, Kathiawar (21.97 N, 71.57 E).
Orbit: JPL Small-Body Database, solution SAO_2008, two-body, equinox J2000. The heliocentric position is worked out here
(Kepler, near-parabolic); the Sun's place comes from PyEphem. Prints dusk and dawn altitude and compass bearing."""
import math, ephem
E,Q,TP=0.995125,1.035412,2382768.2562; INC,NODE,PERI=[math.radians(x) for x in (106.9342,143.0497,65.4097)]
K=0.01720209895; OBL=math.radians(23.4392911)
def helio(jd):
    a=Q/(1-E); M=K/a**1.5*(jd-TP); x=M/(1-E) if abs(M)<1e-4 else math.copysign((6*abs(M))**(1/3),M)
    for _ in range(200):
        dx=(x-E*math.sin(x)-M)/(1-E*math.cos(x)); x-=dx
        if abs(dx)<1e-13: break
    X=a*(math.cos(x)-E); Y=a*math.sqrt(1-E*E)*math.sin(x); r=math.hypot(X,Y); u=math.atan2(Y,X)+PERI
    xe=r*(math.cos(NODE)*math.cos(u)-math.sin(NODE)*math.sin(u)*math.cos(INC)); ye=r*(math.sin(NODE)*math.cos(u)+math.cos(NODE)*math.sin(u)*math.cos(INC)); ze=r*math.sin(u)*math.sin(INC)
    return (xe, ye*math.cos(OBL)-ze*math.sin(OBL), ye*math.sin(OBL)+ze*math.cos(OBL)), r
def place(d):
    """d: ephem.Date (UT). Returns ra, dec (J2000), r, distance from Earth, angle from the Sun."""
    s=ephem.Sun(); s.compute(d,epoch='2000'); R=s.earth_distance; sx=(R*math.cos(s.a_dec)*math.cos(s.a_ra),R*math.cos(s.a_dec)*math.sin(s.a_ra),R*math.sin(s.a_dec))
    h,r=helio(float(d)+2415020.0); g=[h[i]+sx[i] for i in range(3)]; D=math.sqrt(sum(v*v for v in g))
    el=math.acos(sum(g[i]*sx[i] for i in range(3))/D/R); return math.atan2(g[1],g[0])%(2*math.pi), math.asin(g[2]/D), r, D, el
def altaz(d,ra,dec,lat=21.97,lon=71.57):
    f=ephem.FixedBody(); f._ra,f._dec,f._epoch=ra,dec,'2000'; o=ephem.Observer(); o.lat,o.lon,o.date,o.pressure=str(lat),str(lon),d,0; f.compute(o)
    return math.degrees(f.alt),math.degrees(f.az),ephem.constellation(f)[1]
def twilight(y,m,d,rise):
    o=ephem.Observer(); o.lat,o.lon,o.pressure,o.horizon='21.97','71.57',0,'-12'; o.date=ephem.Date((y,m,d,7 if not rise else -5 % 24)) if not rise else ephem.Date(ephem.Date((y,m,d))-6/24)
    return (o.next_rising if rise else o.next_setting)(ephem.Sun(),use_center=True)
if __name__=="__main__":
    print("date        r    dist  sun-angle  RA h  dec  constellation | dusk alt az | dawn alt az")
    for y,m,d in [(1811,3,25),(1811,4,11),(1811,5,1),(1811,5,15),(1811,5,23),(1811,6,1),(1811,6,10),(1811,6,20),(1811,7,15),(1811,8,20),(1811,9,1),(1811,9,15),(1811,10,1),(1811,10,16),(1811,11,1),(1811,11,15),(1811,12,1),(1811,12,15),(1812,1,10)]:
        k=twilight(y,m,d,False); w=twilight(y,m,d,True); ra,de,r,D,el=place(k); a=altaz(k,ra,de); ra2,de2,*_=place(w); b=altaz(w,ra2,de2)
        print("%d-%02d-%02d %5.2f %5.2f %6.0f %8.1f %6.1f  %-14s | %4.0f %4.0f | %4.0f %4.0f"%(y,m,d,r,D,math.degrees(el),math.degrees(ra)/15,math.degrees(de),a[2],a[0],a[1],b[0],b[1]))
