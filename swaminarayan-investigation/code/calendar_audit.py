"""Weekday audit of every BC date that names a weekday. Tests whether the text's calendar is internally sound and which year-reckoning it uses."""
import csv,sys,samvat
rows=[("BC 10.12-13","Birth of Dharmadev",1796,8,"sud",11,"Wednesday"),
("BC 11.8","Birth of Bhakti",1798,8,"sud",15,"Wednesday"),
("BC 16.31-32","Birth of Ghanshyam (night birth)",1837,1,"sud",9,"Monday"),
("BC 24.51","Death of mother",1848,8,"sud",10,"Saturday"),
("BC 35.43","Arrival at Loj",1856,5,"vad",6,""),
("BC 36.9","Birth of Ramanand Swami",1795,5,"vad",8,""),
("BC 45.23","Initiation at Piplana",1857,8,"sud",11,""),
("BC 47.31","Death of Ramanand Swami",1858,9,"sud",13,""),
("BC 161.21","Death of Swaminarayan (midday)",1886,3,"sud",10,"Tuesday"),
("BC 161.22","Earlier grave illness",1861,10,"sud",15,""),
("BC 161.24","Grave illness at Jaliya",1870,7,"sud",15,""),
("BC 161.25","Grave illness at Gadhada",1877,2,"sud",12,""),
("BC 161.26","Grave illness at Ganesh Dholka",1878,12,"sud",8,""),
("BC 161.27","Grave illness at Panchala",1879,1,"sud",9,""),
("BC 161.28","Onset of final illness",1886,10,"sud",2,""),
("BC 164.52","Completion of BC",1887,7,"sud",13,"Thursday")]
w=csv.writer(open(sys.argv[1],"w",newline="") if len(sys.argv)>1 else sys.stdout)
w.writerow(["locator","event","samvat","month","paksha","tithi","weekday_in_text","reckoning","date_ce_gregorian","computed_weekday","weekday_match"])
for loc,ev,y,m,p,t,wd in rows:
    for r,l in samvat.convert(y,m,p,t).items():
        for d,ad,q in l:
            n=d.strftime("%A"); ok="" if not wd else ("exact" if n==wd else ("+/-1 day" if abs((list(__import__('calendar').day_name).index(n)-list(__import__('calendar').day_name).index(wd)+3)%7-3)==1 else "no"))
            w.writerow([loc,ev,y,samvat.MONTHS[m]+(" (adhika)" if ad else ""),p,t,wd,r,d,n,ok])
