"""Lunar eclipses by the rules of the modern Surya-siddhanta (Burgess 1860, chs. 1, 2, 4), without bija corrections, compared with
modern positions. Purpose: could an almanac in Vadodara have announced a monsoon lunar eclipse that was not seen?
Not a reconstruction of any actual almanac: Gujarat makers mostly used later handbooks."""
import math, sys, ephem
sys.path.insert(0,__file__.rsplit('/',1)[0])
D=1577917828.; REV={'sun':4320000.,'moon':57753336.,'apo':488203.,'node':-232238.}
UJJ=75.7683; K0=588465.5-UJJ/360   # Kali epoch, midnight at Ujjain, in UT
def mean(b,n,z=0): return (z+360*((REV[b]*n/D)%1))%360
s_=lambda x:math.sin(math.radians(x))
def true(b,n):
    m=mean(b,n); apo=77+17/60. if b=='sun' else mean('apo',n,90)
    k=(apo-m); a=s_(k); e0,e1=(14,13+40/60.) if b=='sun' else (32,31+40/60.)
    e=e0-(e0-e1)*abs(a)
    return (m+math.degrees(math.asin(e/360*a)))%360
def elong(n): return (true('moon',n)-true('sun',n)-180+180)%360-180
def full(n):
    for _ in range(40): n-=elong(n)/12.19
    return n
def ecl(n):
    mo=(true('moon',n+.5)-true('moon',n-.5))%360*60; su=(true('sun',n+.5)-true('sun',n-.5))%360*60
    kM=mo/790.58; kS=su/59.136
    moon=32*kM; suci=1600*kM; shadow=(suci-(6500*kS-1600)*480/6500.)/15
    lat=270*abs(s_(true('moon',n)-mean('node',n,180)))
    return ((shadow+moon)/2-lat)/moon
def main(y0,y1):
    from ecl import geo,alt
    rows=[]; n=ephem.julian_date(ephem.Date(f'{y0}/1/1'))-K0
    end=ephem.julian_date(ephem.Date(f'{y1+1}/1/1'))-K0
    n=full(n+15)
    while n<end:
        ss=ecl(n); t=ephem.Date(n+K0-2415020.0)
        best=min((geo(ephem.Date(t+k/1440.))[0],k) for k in range(-720,721,4)); g=ephem.Date(t+best[1]/1440.); sep,u,p,rm=geo(g)
        mu=(u+rm-sep)/(2*rm); rows.append((t,ss,g,mu)); n=full(n+29.53)
    return rows
if __name__=='__main__':
    from ecl import alt
    y0,y1=int(sys.argv[1]),int(sys.argv[2])
    import statistics
    R=main(y0,y1); both=[r for r in R if r[1]>0 and r[3]>0]; fa=[r for r in R if r[1]>0>=r[3]]; miss=[r for r in R if r[1]<=0<r[3]]
    L=73.2/360
    print(len(R),'full moons; both',len(both),'false alarms',len(fa),'missed',len(miss))
    d=[(r[0]-r[2])*24 for r in both]; print('time error h: mean %.2f sd %.2f min %.2f max %.2f'%(statistics.mean(d),statistics.pstdev(d),min(d),max(d)))
    print('magnitude error: mean %.2f sd %.2f'%(statistics.mean([r[1]-r[3] for r in both]),statistics.pstdev([r[1]-r[3] for r in both])))
    for nm,X in(('false alarm',fa),('missed',miss)):
        for r in X: print(nm,ephem.Date(r[0]+L).datetime().strftime('%Y-%m-%d %H:%M'),'SS mag %.2f'%r[1],'| real max',ephem.Date(r[2]+L).datetime().strftime('%m-%d %H:%M'),'umbral %.2f'%r[3],'Moon alt %.0f'%alt(r[2]))
    print('monsoon (Jun-Oct) full moons with either:')
    for r in R:
        m=ephem.Date(r[0]+L).datetime()
        if m.month in(6,7,8,9,10) and (r[1]>-0.15 or r[3]>-0.15): print(m.strftime('%Y-%m-%d %H:%M'),'SS mag %.2f'%r[1],'| real',ephem.Date(r[2]+L).datetime().strftime('%m-%d %H:%M'),'umbral %.2f'%r[3],'alt %.0f'%alt(r[2]),'alt at SS time %.0f'%alt(r[0]))
