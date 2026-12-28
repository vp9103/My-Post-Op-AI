"""Agreement between first and second coding of 59 randomly drawn reports (seed 18300601). Internal check: both readers are models of one family."""
import csv,collections,os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R=list(csv.DictReader(open(P+'/08_validation/second_coding_60.csv',encoding='utf8')))
def kappa(p):
    n=len(p);a=collections.Counter(x for x,_ in p);b=collections.Counter(y for _,y in p);same=sum(x==y for x,y in p);e=sum(a[k]*b[k] for k in a)/n/n
    return same,n,(same/n-e)/(1-e) if e<1 else 1
def run():
    c=[(r['class_first'],r['class_second']) for r in R];p=[(r['proximity_first'],r['proximity_second']) for r in R]
    f=lambda x:x in('A3','A4');g=lambda x:x in('P1','P2')
    return {'class':kappa(c),'public_or_physical':kappa([(f(x),f(y)) for x,y in c]),'proximity':kappa(p),'author_present_or_saw_trace':kappa([(g(x),g(y)) for x,y in p]),'a4_first':sum(x=='A4' for x,_ in c),'a4_second':sum(y=='A4' for _,y in c)}
if __name__=='__main__': print(run())
