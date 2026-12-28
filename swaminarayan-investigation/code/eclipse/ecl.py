"""Lunar eclipses 1826-1852: umbral/penumbral magnitude at greatest eclipse and the Moon's altitude at Vadodara.
Positions from PyEphem (VSOP87/ELP approximations). Shadow radii by Danjon's rule (1.01 x parallax enlargement)."""
import ephem, math, sys

def geo(t):
    s=ephem.Sun(); m=ephem.Moon(); s.compute(t,epoch=t); m.compute(t,epoch=t)
    # antisolar point
    ra=(s.g_ra+math.pi)%(2*math.pi); dec=-s.g_dec
    sep=ephem.separation((m.g_ra,m.g_dec),(ra,dec))
    pm=math.asin(6378.14/(m.earth_distance*149597870.7)); ps=math.asin(6378.14/(s.earth_distance*149597870.7))
    rs=math.asin(696000/(s.earth_distance*149597870.7)); rm=math.asin(1737.4/(m.earth_distance*149597870.7))
    u=1.01*pm+ps-rs; p=1.01*pm+ps+rs
    return float(sep),u,p,rm
def alt(t):
    o=ephem.Observer(); o.lat,o.lon='22.30','73.20'; o.elevation=30; o.date=t; o.pressure=1010
    m=ephem.Moon(o); return math.degrees(m.alt)
def _run(y0,y1):
  t=ephem.Date(f"{y0}/1/1")
  while True:
      f=ephem.next_full_moon(t)
      if f.triple()[0]>y1: break
      best=min(((geo(ephem.Date(f+k/1440.))[0],k) for k in range(-240,241,2)))
      g=ephem.Date(f+best[1]/1440.); sep,u,p,rm=geo(g)
      mu=(u+rm-sep)/(2*rm); mp=(p+rm-sep)/(2*rm)
      if mp>0:
          # partial phase limits
          lim=[k for k in range(-240,241,2) if (lambda q:q[0]<q[1]+q[3])(geo(ephem.Date(g+k/1440.)))]
          lt=ephem.Date(g+73.2/360)
          a=alt(g); vis=''
          if lim:
              al=[alt(ephem.Date(g+k/1440.)) for k in lim]; vis=f'partial phase {lim[-1]-lim[0]} min, alt {al[0]:.0f}..{max(al):.0f}..{al[-1]:.0f}'
          print(f'{lt.datetime():%Y-%m-%d %H:%M} LMT  umbral {mu:+.2f} penumbral {mp:.2f}  Moon alt at max {a:+.0f}  {vis}')
      t=ephem.Date(f+5)
if __name__=='__main__': _run(int(sys.argv[1]),int(sys.argv[2]))
