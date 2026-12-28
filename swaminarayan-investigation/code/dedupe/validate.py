"""Compare the final grouping with pairs labelled by hand. The sample was drawn mostly from similar pairs, so recall for pairs that look unlike each other is not measured."""
import csv,os
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ev={r['attestation_id']:r['event_id'] for r in csv.DictReader(open(P+'/03_database/csv/attestations.csv',encoding='utf8'))}
c={'tp':0,'fp':0,'fn':0,'tn':0}
for r in csv.DictReader(open(P+'/08_validation/dedupe_hand_labels.csv',encoding='utf8')):
    h=r['hand_label_strict_rule']=='same';s=ev[r['a']]==ev[r['b']];k=('t' if h==s else 'f')+('p' if s else 'n');c[k]+=1
    if h!=s: print(k,r['a'],r['b'])
print(c,'precision',round(c['tp']/(c['tp']+c['fp']),3),'recall',round(c['tp']/(c['tp']+c['fn']),3))
