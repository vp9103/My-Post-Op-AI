"""Decoder for Gujarati text set in the legacy (non-Unicode) SULEKH / GopikaTwo fonts.
The code table was derived by aligning a book printed in these fonts (Nishkulanand Kavya, Kundal) with an
independent Unicode web text of the same poems (2,584 line pairs), and is tested by test_sulekh.py.
usage: python3 sulekh.py FILE.pdf OUT_DIR FIRST LAST   (one text file per PDF page) """
import re,sys,subprocess,os
FULL={'Ù':'શ્ર','Ú':'હ','Ó':'ર','Õ':'વ','Ñ':'મ','Ç':'ણ','Ò':'ય','½':'ગ','»':'ક','Á':'જ','Í':'પ','Ì':'ન','È':'ત','Ö':'સ','×':'શ','Ø':'ષ','Ê':'દ','Ë':'ધ','É':'થ','Å':'ડ','Â':'ઝ','Ã':'ટ','Ä':'ઠ','¼':'ખ','¾':'ઘ','¿':'ચ','À':'છ','Î':'ફ','Ï':'બ','Ð':'ભ','Ô':'લ','Û':'ળ','Ü':'ક્ષ','Ý':'ત્ર','Æ':'ઢ',
 '}':'દ્ધ','¢':'હ્મ','¨':'દ્ર','@':'શ્ચ','œ':'શ્વ','Þ':'જ્ઞ','®':'ક્ર','{':'હ્ન','ƒ':'ન્ન',']':'દ્વ','[':'હ્ય','¤':'હ્લ','Y':'દ્ય','_':'હૃ','á':'અ','é':'ઉ','ê':'ઊ','æ':'ઈ','å':'ઇ','°':'ઋ','‘':'જી','’':'જા','H':'હ્વ','h':'સ્ત્ર','>':'ક્ક','~':'જ્જ','q':'ક્ત','M':'દ્મ','Q':'ઠ્ઠ','`':'જ્ર','§':'દ્દ'}
HALF={'w':'ષ્','t':'ત્','s':'સ્','k':'ક્','v':'વ્','l':'લ્','p':'પ્','S':'શ્','j':'જ્','n':'ન્','m':'મ્','g':'ગ્','K':'ખ્','c':'ચ્','N':'ણ્','T':'થ્','b':'બ્','x':'ક્ષ્','D':'ધ્','B':'ભ્','L':'ળ્','^':'ત્ત્','X':'ત્ર્','J':'સ્ર્','y':'ય્','G':'ઘ્','W':'શ્'}
SIGN={'ä':'ી','í':'ો','ë':'ે','â':'ા','ï':'ં','ç':'ુ','è':'ૂ','ì':'ૈ','ö':'ૃ','î':'ૌ','ð':'ઃ'}
def load(extra):
    pass
SPECIAL={}
def decode(s):
    s=s.replace('INDEX','')
    # expand composite codes into (kind,text) tokens, then reorder
    toks=[]
    for c in s:
        if c in SPECIAL:
            toks+=SPECIAL[c]
        elif c=='ã': toks.append(('PRE_I','િ'))
        elif c=='i': toks.append(('PRE_IM','િં'))
        elif c=='ý': toks.append(('RAK','્ર'))
        elif c=='ô': toks.append(('REPH','ર્'))
        elif c=='õ': toks.append(('REPH','ર્')); toks.append(('SIGN','ં'))
        elif c=='ó': toks.append(('OTHER','૦'))
        elif c=='þ': toks.append(('REPH','ર્')); toks.append(('SIGN','ી'))
        elif c=='ü': toks.append(('PRE_IR','િ'))
        elif c=='e': toks.append(('SIGN','ે')); toks.append(('SIGN','ં'))
        elif c=='o': toks.append(('SIGN','ો')); toks.append(('SIGN','ં'))
        elif c=='I': toks.append(('SIGN','ી')); toks.append(('SIGN','ં'))
        elif c=='E': toks+= [('SIGN','ૈ'),('SIGN','ં')]
        elif c in 'uU': toks+= [('FULL','હ'),('SIGN','ુ')]
        elif c=='R': toks+= [('FULL','ર'),('SIGN','ૂ')]
        elif c=='d': toks+= [('FULL','દ'),('SIGN','ૃ')]
        elif c=='÷': toks.append(('RAK','્ર'))
        elif c=='z': toks.append(('VIR','્'))
        elif c=='r': toks+= [('FULL','ર'),('SIGN','ુ')]
        elif c=='#': toks+= [('FULL','ર'),('SIGN','ૂ')]
        elif c=='¥': toks.append(('SUBYA','્ય'))
        elif c=='¦': toks+= [('FULL','દ'),('SIGN','ૃ')]
        elif c=='ø': toks.append(('OTHER','ઉં'))
        elif c=='ù': toks.append(('OTHER','ઊં'))
        elif c=='*': toks.append(('PRE_I','િ'))
        elif c=='ñ': toks.append(('OTHER',' ।'))
        elif c in FULL: toks.append(('FULL',FULL[c]))
        elif c in HALF: toks.append(('HALF',HALF[c]))
        elif c in SIGN: toks.append(('SIGN',SIGN[c]))
        else: toks.append(('OTHER',c))
    out=[]; i=0; n=len(toks)
    # build clusters: [halves]* FULL [RAK|SUBYA]* signs*
    pend=None; cur=None
    def flush():
        nonlocal cur
        if cur: 
            h=''.join(cur['half'])+cur['base']; pre='ર્' if cur['reph'] else ''
            sg=cur['signs']; vow=''.join(x for x in sg if x not in 'ંઃ'); an=''.join(x for x in sg if x in 'ંઃ')
            out.append(pre+h+vow+an); cur=None
    halves=[]
    for k,t in toks:
        if k in('PRE_I','PRE_IM','PRE_IR'):
            flush(); 
            if halves: out.append(''.join(halves)); halves=[]
            pend=(k,t)
        elif k=='HALF':
            flush(); halves.append(t)
        elif k=='FULL':
            flush(); cur={'half':halves,'base':t,'reph':False,'signs':[]}; halves=[]
            if pend:
                cur['signs'].append('િ')
                if pend[0]=='PRE_IM': cur['signs'].append('ં')
                if pend[0]=='PRE_IR': cur['reph']=True
                pend=None
        elif k in('RAK','SUBYA'):
            if cur:
                # insert after base, before signs
                cur['base']+=t
            else: out.append(t)
        elif k=='REPH':
            if cur: cur['reph']=True
            else: out.append(t)
        elif k=='SIGN':
            if cur:
                if cur['base'].endswith('્'): cur['base']=cur['base']
                cur['signs'].append(t)
            elif halves and t in 'ાોૌ':   # half form + vertical bar = full consonant
                b=halves.pop(); cur={'half':halves,'base':b[:-1],'reph':False,'signs':[]}; halves=[]
                if pend:
                    cur['signs'].append('િ'); 
                    if pend[0]=='PRE_IM': cur['signs'].append('ં')
                    if pend[0]=='PRE_IR': cur['reph']=True
                    pend=None
                if t=='ો': cur['signs'].append('ે')
                if t=='ૌ': cur['signs'].append('ૈ')
            else: out.append(t)
        elif k=='VIR':
            flush(); out.append(t)
        else:
            flush()
            if halves: out.append(''.join(halves)); halves=[]
            if pend: out.append(pend[1]); pend=None
            out.append(t)
    flush()
    if halves: out.append(''.join(halves))
    if pend: out.append(pend[1])
    r=''.join(out)
    r=r.replace('અા','આ').replace('અો','ઓ').replace('અૌ','ઔ').replace('અે','એ').replace('અૈ','ઐ').replace('આે','ઓ').replace('આૈ','ઔ')
    r=r.replace('ાે','ો').replace('ાૈ','ૌ').replace('્ા','').replace('ેં ','ેં ')
    return r
def page_text(pdf,a,b):
    r=subprocess.run(['pdftotext','-f',str(a),'-l',str(b),pdf,'-'],capture_output=True).stdout.decode('utf8','replace')
    return r.split('\x0c')
if __name__=='__main__':
    pdf,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(out,exist_ok=True)
    for k,t in enumerate(page_text(pdf,a,b)[:b-a+1]):
        open(f'{out}/p{a+k:04d}.txt','w',encoding='utf8').write('\n'.join(decode(l) for l in t.split('\n')))
