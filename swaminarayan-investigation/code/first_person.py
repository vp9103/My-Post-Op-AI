"""List every report of class A2-A4 whose author took part, was present or saw a trace (P1-P2)."""
import csv
R=[r for r in csv.DictReader(open('03_database/csv/attestations.csv',encoding='utf8')) if r['anomaly_class'] in('A2','A3','A4') and r['proximity'] in('P1','P2')]
R.sort(key=lambda r:(-int(r['anomaly_class'][1]),r['work'],r['attestation_id']))
F=['anomaly_class','attestation_id','event_id','work','author','locator','page','title','sequence','asserted_anomaly','proximity','basis_note','ordinary_notes','source_url']
w=csv.DictWriter(open('05_analysis/cumulative/first_person_reports.csv','w',encoding='utf8',newline=''),F,extrasaction='ignore',lineterminator='\n'); w.writeheader(); w.writerows(R)
import collections; print(len(R),collections.Counter(r['anomaly_class'] for r in R),{c:len({r['event_id'] for r in R if r['anomaly_class']==c}) for c in('A2','A3','A4')})
