import gzip,re,glob,os,sys,html
B=os.path.join(os.environ.get('WORK','work'),'mukt','')
os.makedirs(B+'txt',exist_ok=True)
for f in sorted(glob.glob(B+'raw/*.gz')):
    o=B+'txt/'+os.path.basename(f)[:-8]+'.txt'
    if os.path.exists(o): continue
    t=gzip.open(f,'rt',encoding='utf8',errors='replace').read()
    b=t[t.find('<body'):]
    b=re.sub(r'<script.*?</script>|<style.*?</style>','',b,flags=re.S)
    b=re.sub(r'<br\s*/?>|</p>|</div>|</li>|</h\d>','\n',b)
    b=html.unescape(re.sub(r'<[^>]+>','',b))
    L=[re.sub(r'\s+',' ',x).strip() for x in b.split('\n')]
    open(o,'w',encoding='utf8').write('\n'.join(x for x in L if x))
