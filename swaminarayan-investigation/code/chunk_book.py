"""Join decoded page files into reading chunks with page markers, line breaks inside a page removed.
usage: chunk_book.py PAGEDIR OUTDIR PREFIX [CHARS_PER_CHUNK]"""
import sys,os,glob,re
pd,od,pre=sys.argv[1:4]; size=int(sys.argv[4]) if len(sys.argv)>4 else 28000
os.makedirs(od,exist_ok=True); buf='';k=0;first=None;last=None
def flush():
    global buf,k,first
    if not buf: return
    k+=1; open(f'{od}/{pre}_{k:03d}_p{first}-{last}.txt','w',encoding='utf8').write(buf); buf='';first=None
for f in sorted(glob.glob(pd+'/p*.txt')):
    n=os.path.basename(f)[1:5]; L=[l.strip() for l in open(f,encoding='utf8')]; L=[l for l in L if l]
    out=''
    for l in L:
        if out and (len(l)<4 and not re.search('[\u0a80-\u0aff]',l)): out+=' '+l; continue
        prev=out.rsplit('\n',1)[-1]
        if out and (re.search(r'(ઃ|[।૦]|\.\.\.\d*)$',prev) and len(prev)<90): out+='\n'+l
        elif out.endswith('-'): out=out[:-1]+l
        else: out+=(' ' if out else '')+l
    if first is None: first=n
    last=n; buf+=f'=== p.{n} ===\n'+re.sub(r'[ \t]+',' ',out)+'\n'
    if len(buf)>=size: flush()
flush(); print(pre,k,'chunks')
