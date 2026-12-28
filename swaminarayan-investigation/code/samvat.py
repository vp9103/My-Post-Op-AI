"""Hindu luni-solar date -> civil date (Gregorian), computed astronomically (tithi at sunrise, true sun/moon, Lahiri-type sidereal
longitudes) for Gadhada/Kathiawar. Amanta months (Gujarat usage). Year reckonings: K=Karttikadi (Gujarat), A=Ashadhadi (Halar/Kutch), C=Chaitradi.
CLI: samvat.py YEAR MONTH(1=Chaitra..12=Phalguna) sud|vad TITHI   -> prints candidates with weekdays for each reckoning."""
import ephem, math, sys, datetime as dt
MONTHS=["","Chaitra","Vaishakh","Jeth","Ashadh","Shravan","Bhadarva","Aso","Kartak","Magshar","Posh","Maha","Fagan"]
def lon(body,d):
    b=body(d); e=ephem.Ecliptic(ephem.Equatorial(b.g_ra,b.g_dec,epoch=d),epoch=d); return math.degrees(e.lon)
def ayan(d): # Lahiri approx: 23.853 deg at J2000, 50.29"/yr
    return 23.853+(d-ephem.Date('2000/1/1.5'))/365.25*50.29/3600
def sunrise(day,lat='21.96',lonn='71.58'):
    o=ephem.Observer(); o.lat,o.lon=lat,lonn; o.pressure=0; o.horizon='-0:34'
    o.date=ephem.Date(day.strftime('%Y/%m/%d'))-6/24; return o.next_rising(ephem.Sun())
def tithi(d): return int(((lon(ephem.Moon,d)-lon(ephem.Sun,d))%360)//12)+1   # 1..30
def sidsun(d): return (lon(ephem.Sun,d)-ayan(d))%360
def prev_nm(d): return ephem.previous_new_moon(d)
def month_of(d):
    """amanta month index and adhika flag for instant d"""
    a=ephem.previous_new_moon(d); b=ephem.next_new_moon(d)
    ra=int(sidsun(a)//30); rb=int(sidsun(b)//30)
    return ((ra+1)%12)+1, ra==rb      # Sun in Pisces(11) at new moon -> Chaitra(1)
def find(greg_from,greg_to,month,pak,t):
    want=t if pak=="sud" else t+15; res=[]; day=greg_from
    while day<=greg_to:
        s=sunrise(day)
        m,ad=month_of(s)
        ti=tithi(s); 
        if m==month and ti==want: res.append((day,ad,"exact"))
        else:
            s2=sunrise(day+dt.timedelta(1))
            if m==month and ti<want<tithi(s2): res.append((day,ad,"kshaya: tithi falls within this day"))
        day+=dt.timedelta(1)
    return res
def convert(y,month,pak,t):
    """returns dict reckoning->list"""
    out={}
    base={"C":y-57,"K":y-57 if month>=8 else y-56,"A":y-57 if month>=4 else y-56}
    for r,g in base.items():
        # Gregorian year in which that month falls (Chaitra~Mar/Apr of g); Posh-Fagan fall in g+1
        if month<=9: a,b=dt.date(g,2,20),dt.date(g+1,1,20)
        else: a,b=dt.date(g,12,1),dt.date(g+1,4,25)
        lo=dt.date(g,3,1)+dt.timedelta(days=int((month-1)*29.5)-5); hi=lo+dt.timedelta(days=75)
        out[r]=find(lo,hi,month,pak,t)
    return out
if __name__=="__main__":
    y,m,p,t=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4])
    for r,l in convert(y,m,p,t).items():
        for d,ad,q in l: print(f"S.{y} {MONTHS[m]} {p} {t} [{r}] -> {d} {d.strftime('%A')}{' (adhika)' if ad else ''} {q}")
