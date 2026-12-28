"""Decoder for Gujarati text set in the legacy B-Bharati ("Gopika"-type) fonts.
Table written by hand from sample words, then checked against a word list taken from the other decoded books (see --test).
Lines in the separate Sanskrit font of the same books use another code; they are kept but marked with a leading '§SA§'.
usage: python3 bbharati.py FILE.pdf OUT_DIR FIRST LAST        one text file per PDF page
       python3 bbharati.py --test FILE.pdf WORDLIST FIRST LAST share of words found in WORDLIST"""
import sys,os,re,subprocess
FULL={'{':'મ','ð':'વ','h':'ર','Þ':'ય','s':'જ','f':'ક','n':'હ','z':'ડ','x':'ટ','X':'ઠ','Z':'ઢ','V':'ફ','¤':'ળ','Ë':'દ','A':'છ','Í':'ઝ','÷':'લ','ý':'ણ',
 '©':'શ્ર','«':'પ્ર','¢':'ક્ર','†':'સ્ત્ર','ü':'ષ્ટ','ï':'શ્વ','î':'દ્વ','ÿ':'દ્ર','c':'ષ્ઠ','ù':'શ્ચ','ã':'દ્ય','™':'ન','ñ':'હ્મ','Ø':'દ્ધ','È':'દ્મ','b':'હ્વ',
 'ó':'પ્ત','ö':'હ્ન','@':'જ્ર','ê':'ઠ્ઠ','è':'ટ્ટ','¬':'ક્ક','Æ':'દ્દ','C':'હ્લ','‚':'સ','ƒ':'બ','Œ':'ત','…':'પ','„':'ગ','þ':'શ','¾':'ખ','½':'ઘ','¼':'ભ','Ä':'ધ','[':'ચ','y':'અ','E':'ઈ','R':'ઇ','W':'ઉ','Q':'ઊ','É':'ઋ'}
HALF={'L':'ન','M':'સ','í':'ત','Ã':'પ','Ú':'થ','ø':'ગ','ç':'બ','»':'ષ','û':'ક્ષ','º':'ત્ર','¿':'જ્ઞ','æ':'ધ','Õ':'લ','Ô':'વ','õ':'ક','B':'મ','Ì':'હ્ય','é':'ળ','Û':'ણ','ß':'જ','Ï':'ખ','Î':'ઘ','Ç':'ભ','å':'ચ','¥':'ત્ત','~':'શ','&':'શ','G':'ય'}
COMBO={'ò':('જ','ા'),'S':('જ','ી'),'Y':('ર','ૂ'),'Á':('ર','ુ'),'á':('દ','ૃ'),'Ó':('હ','ૃ')}
SIGN={'e':'ી','w':'ુ','q':'ૂ',']':'ૃ','u':'ે','i':'ૈ','t':'ં','ª':'ીં','U':'ેં','I':'ૈં','T':'્'}
OTHER={'Ÿ':'ઊં','ô':'ઉં'}
SA=set('²¢±‡ÜÝÐ|H¯')
def decode(line):
    if sum(c in SA for c in line)>max(3,0.12*len(line)): return '§SA§ '+line
    out=[]; cur=None; pre=''; halves=''
    def fl():
        nonlocal cur
        if cur is None: return
        s=cur['s']; an=''.join(x for x in s if x in 'ંઃ'); s=''.join(x for x in s if x not in 'ંઃ')
        out.append(('ર્' if cur['r'] else '')+cur['b']+s+an); cur=None
    def new(b,s=''):
        nonlocal cur,pre,halves
        fl(); cur={'b':halves+b,'s':s,'r':False,'half':False}; halves=''
        if pre:
            cur['s']+= 'િ'+('ં' if pre=='n' else ''); cur['r']=(pre=='r'); pre=''
    i=0;n=len(line)
    while i<n:
        c=line[i]; nx=line[i+1] if i+1<n else ''
        if c in FULL: new(FULL[c])
        elif c in COMBO: new(*COMBO[c])
        elif c in HALF:
            if nx=='k': new(HALF[c]); i+=1
            elif nx in 'úÙ' and nx: # half + rakar + bar
                if i+2<n and line[i+2]=='k': new(HALF[c]+'્ર'); i+=2
                else: new(HALF[c]+'્ર'); i+=1
            else:
                fl(); halves+=HALF[c]+'્'
        elif c in 'rÂ': fl(); pre='i'
        elif c=='®': fl(); pre='n'
        elif c=='Š': fl(); pre='r'
        elif c=='k':
            if cur: cur['s']+='ા'
            elif halves: b=halves[:-1]; halves=''; new(b)
            else: out.append('ા')
        elif c in SIGN:
            if cur: cur['s']+=SIGN[c]
            elif halves: b=halves[:-1]; halves=''; new(b); cur['s']+=SIGN[c]
            else: out.append(SIGN[c])
        elif c in 'oO':
            if cur:
                cur['r']=True
                if c=='O': cur['s']+='ં'
            else: out.append('ર્')
        elif c in 'úÙ':
            if cur: cur['b']+='્ર'
            else: out.append('્ર')
        elif c=='â':
            if cur: cur['b']+='્ય'
            else: out.append('્ય')
        elif c in OTHER: fl(); out.append(OTHER[c])
        elif c==':' and cur and cur['s'][-1:] in ('ુ','') and nx and nx not in ' -\n': cur['s']+='ઃ'
        else:
            fl()
            if halves: out.append(halves); halves=''
            if pre: out.append('િ'); pre=''
            out.append(c)
        i+=1
    fl()
    if halves: out.append(halves)
    r=''.join(out)
    r=r.replace('ાે','ો').replace('ાૈ','ૌ').replace('ાેં','ોં')
    for a,b in (('અા','આ'),('અો','ઓ'),('અૌ','ઔ'),('અે','એ'),('અૈ','ઐ')): r=r.replace(a,b)
    r=r.replace('ાુ','ુ').replace('ાૂ','ૂ')
    return r.replace('આે','ઓ')
def pages(pdf,a,b): return subprocess.run(['pdftotext','-f',str(a),'-l',str(b),pdf,'-'],capture_output=True).stdout.decode('utf8','replace').split('\x0c')[:b-a+1]
if __name__=='__main__':
    if sys.argv[1]=='--test':
        pdf,wl,a,b=sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); W=set(open(wl,encoding='utf8').read().split())
        import collections; bad=collections.Counter(); N=0; raw={}
        for t in pages(pdf,a,b):
            for l in t.split('\n'):
                d=decode(l)
                if d.startswith('§SA§'): continue
                rw=l.split(); dw=d.split()
                for k,w in enumerate(dw):
                    w2=re.sub(r'[^\u0a80-\u0aff]','',w)
                    if len(w2)<2: continue
                    N+=1
                    if w2 not in W: bad[w2]+=1; raw[w2]=rw[k] if len(rw)==len(dw) else ''
        print('words',N,'not in list',sum(bad.values()),round(100*sum(bad.values())/N,2),'%'); print([(w,c,raw[w]) for w,c in bad.most_common(90)])
    else:
        pdf,o,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(o,exist_ok=True)
        for k,t in enumerate(pages(pdf,a,b)): open(f'{o}/p{a+k:04d}.txt','w',encoding='utf8').write('\n'.join(decode(l) for l in t.split('\n')))
