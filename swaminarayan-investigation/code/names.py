"""Name and place normalisation for the evidence database.
A name is reduced to a consonant skeleton so that spelling variants (Muktanand / Muktananda, Ladkibai / Ladkiba) meet.
Skeletons are an aid to matching. The original spelling is always kept in the record."""
import re
GUJ={'ક':'k','ખ':'k','ગ':'g','ઘ':'g','ઙ':'n','ચ':'c','છ':'c','જ':'j','ઝ':'j','ઞ':'n','ટ':'t','ઠ':'t','ડ':'d','ઢ':'d','ણ':'n','ત':'t','થ':'t','દ':'d','ધ':'d','ન':'n','પ':'p','ફ':'p','બ':'b','ભ':'b','મ':'m','ય':'y','ર':'r','લ':'l','વ':'v','શ':'s','ષ':'s','સ':'s','હ':'h','ળ':'l','ં':'n','ઋ':'r','ૃ':'r'}
HON=set('''swami swamiji muni muniji bhai bhaishri bai ba khachar bhagat bhakta bhakt bhatt bhat maharaj ji shri sri shree sadhu sant sadguru sad brahmachari varni varniraj patel sheth
seth sheth shet shastri pandit dave vyas darbar king raja rana raval rawal thakor thakkar soni suthar kanbi koli brahmin brahman kathi queen lady mother father wife son daughter sister brother elder
younger of the at in and his her a an later named called unnamed devotee devotees monk monks sadhus sadhu nand woman man two three some his others other people muktas old young boy girl
ruler merchant barber potter carpenter goldsmith tailor farmer village from author narrator gods god group family servant companion companions scholar scholars physician attendant attendants'''.split())
SELF=re.compile(r'swaminarayan|sahajanand|nilkanth|ghanshyam|shri ?ji|shri ?hari|^hari\b|maharaj$|narayan muni|sarjudas|harikrishna',re.I)
def _en_skel(w):
    w=w.lower(); w=re.sub(r'[^a-z]','',w)
    w=w.replace('ksh','x').replace('chh','c').replace('ch','c').replace('sh','s').replace('ph','p').replace('gn','jn').replace('w','v').replace('z','j').replace('q','k')
    w=re.sub(r'([kgjtdpbc])h',r'\1',w); w=w.replace('x','ks').replace('f','p')
    w=re.sub(r'(?<=.)[aeiou]','',w); w=re.sub(r'(.)\1+',r'\1',w)
    if w and w[0] in 'aeiou': w={'a':'a','e':'i','i':'i','o':'u','u':'u'}[w[0]]+w[1:]
    return w
def en_key(name):
    """set of skeletons of the distinctive words of an English-letter name"""
    if not name: return set()
    main=re.sub(r'\([^)]*\)',' ',name); par=' '.join(re.findall(r'\(([^)]*)\)',name))
    out=set()
    for part in(main,):
        for w in re.findall(r"[A-Za-z']+",part):
            if not w[0].isupper(): continue
            l=w.lower().strip("'").replace("'s",'')
            if l in HON or len(l)<3: continue
            l=re.sub(r'(bhai|bai|ba|ji|lal|ben|das)$','',l) if len(l)>6 else l
            k=_en_skel(l)
            if len(k)>=2: out.add(k)
    return out
NAMEFIX=[(re.compile(p,re.I),k) for p,k in [
 (r'\bmuktanand','PER:Muktanand Swami'),(r'\bgopalanand|\bkhushal','PER:Gopalanand Swami (Khushal Bhatt)'),(r'\bbrahmanand','PER:Brahmanand Swami'),(r'\bnityanand','PER:Nityanand Swami'),
 (r'\bsachchidanand|\bsacchidanand|\bsatchidanand','PER:Sachchidanand Swami'),(r'\bvyapkanand|\bvyapakanand','PER:Vyapkanand Swami'),(r'\bswarupanand','PER:Swarupanand Swami'),(r'\bgunatitanand|\bmulji sharma','PER:Gunatitanand Swami'),
 (r'\bnishkulanand|\blalji suthar|^lalji\b','PER:Nishkulanand Swami (Lalji Suthar)'),(r'\bramanand','PER:Ramanand Swami'),(r'\bsantdas|\bsantadas','PER:Santdas'),(r'\bparvatbhai|\bparvat bhai|\bparvatbhakta|^parvat\b','PER:Parvatbhai'),
 (r'\bsura ?khachar|\bsurabhakta|\bsuro khachar','PER:Sura Khachar'),(r'\bdada khachar|\buttam raja|\buttamsinh|^uttam\b','PER:Dada Khachar (Uttamsinh)'),(r'\bjivuba|\bmotiba|\bjivubai|^jaya\b','PER:Jivuba (Motiba, Jaya)'),(r'\bladuba|\blalita','PER:Laduba (Lalita)'),
 (r'\bladkiba|\bladkibai','PER:Ladkibai'),(r'\bebhal|\babhay','PER:Ebhal Khachar (Abhay)'),(r'\bsomla','PER:Somla Khachar'),(r'\balaiya','PER:Alaiya Khachar'),(r'\bjiva khachar|\bjivo khachar','PER:Jiva Khachar'),(r'\brampratap','PER:Rampratap'),(r'\bichchharam|\bichharam|\bichcharam','PER:Ichchharam'),
 (r'\bdharmadev|^dharma\b|\bdevasharma|\bhariprasad','PER:Dharmadev'),(r'^bhakti\b|\bpremavati|\bbhaktimata|\bbhaktidevi','PER:Bhaktimata (Premavati)'),(r'\bpremanand|\bpremsakhi','PER:Premanand Swami'),(r'\bshukanand|\bshukmuni|\bshuk muni','PER:Shukanand Swami'),
 (r'\badbhutanand','PER:Adbhutanand Swami'),(r'\bdevanand','PER:Devanand Swami'),(r'\bsiddhanand','PER:Siddhanand Swami'),(r'\bmahanubhavanand','PER:Mahanubhavanand Swami'),(r'\bchaitanyanand','PER:Chaitanyanand Swami'),(r'\bshatanand','PER:Shatanand Muni'),(r'\batmanand','PER:Atmanand Swami'),
 (r'\bbhaguji','PER:Bhaguji'),(r'\bmayaram','PER:Mayaram Bhatt'),(r'\bmukund','PER:Mukund Brahmachari'),(r'\bnaj[ao]n? jogi|\bnajo jogi|\bnaja jogi','PER:Najo Jogiyo'),(r'\brajbai|\brajuba','PER:Rajbai'),(r'\bmeghjit|\bmeghajit|\bmeghji\b','PER:Meghjit'),
 (r'\bsayajirao|\bgaekwad|\bgayakwad','PER:Sayajirao Gaekwad'),(r'\bayodhyaprasad','PER:Ayodhyaprasadji'),(r'\braghuvir','PER:Raghuvirji'),(r'\bshobharam','PER:Shobharam Shastri'),(r'\bardeshar|\bardesar|\bardeser','PER:Ardeshar Kotwal'),(r'\bpranvallabh|\bpranavallabh','PER:Pranvallabh'),(r'\bjivram','PER:Jivram'),
 (r'\bgopal yogi','PER:Gopal Yogi'),(r'\bpibaik','PER:Pibaik'),(r'\bramdas\b|\bramadas','PER:Ramdas Swami'),(r'\bmulji brahmachari','PER:Mulji Brahmachari'),(r'\bkashidas','PER:Kashidas'),(r'\bjoban|\bjoban pagi','PER:Joban Pagi'),(r'\bumai|\bumabai|\bumiyabai|\bumaya','PER:Umaiyabai'),(r'\bjamuna','PER:Jamunabai'),(r'\bjhinabhai|\bzinabhai|\bjinabhai','PER:Zinabhai of Panchala')]]
def person_key(p):
    """returns (key, distinctive?) or None for Swaminarayan himself / unnamed groups"""
    n=(p.get('name_en') or '').strip()
    if not n: return None
    head=re.sub(r'\([^)]*\)','',n)
    for rx,k in NAMEFIX:
        if rx.search(head) and not re.search(r"'s (wife|son|mother|father|brother|sister|daughter|servant|companion|people|men|family)|(wife|son|mother|father|brother|sister|daughter|uncle|nephew|servant)s? of",head,re.I): return k
    if SELF.search(head): return None
    if not head[:1].isupper() or re.match(r'(Two|Three|Four|Five|Some|A |An |The |Unnamed|One |Several|Many|His|Her|People|Villagers|Devotees|Monks|Brahmin |Woman|Man )',head): return None
    ks=en_key(head)
    if not ks: return None
    rel=re.search(r"'s (wife|son|mother|father|brother|sister|daughter)|(wife|son|mother|father|brother|sister|daughter) of",head,re.I)
    return 'SK:'+'-'.join(sorted(ks))+((':'+(rel.group(1) or rel.group(2)).lower()) if rel else '')
PLACEFIX=[(re.compile(p,re.I),k) for p,k in [
 (r'gadhada|gadhpur|durgpur|durgapur|gadhda|gadhpar|dada khachar.s (court|house)|lakshmi ?vadi|gopinath','Gadhada'),(r'vartal|vadtal|varatal|vritalay|vrittalay','Vadtal'),(r'ahmedabad|amdavad|shrinagar|srinagar|navavas','Ahmedabad'),(r'vadodara|baroda','Vadodara'),(r'\bbhuj\b','Bhuj'),(r'mangrol|manglor','Mangrol'),
 (r'jetalpur','Jetalpur'),(r'dabhan','Dabhan'),(r'junagadh|jirnadurg','Junagadh'),(r'ayodhya','Ayodhya'),(r'chhapaiya|chhapiya|chhapaya','Chhapaiya'),(r'\bsurat','Surat'),(r'kariyani|kariyana|kariani','Kariyani'),(r'panchala','Panchala'),(r'meghpur','Meghpur'),(r'botad','Botad'),(r'\bloj','Loj'),(r'loya','Loya'),(r'umreth','Umreth'),
 (r'sarangpur','Sarangpur'),(r'piplana|pipalana|peeplana','Piplana'),(r'akha\b|akhagam|agatrai|aakha','Akha'),(r'bhavnagar','Bhavnagar'),(r'memka','Memka'),(r'manavadar','Manavadar'),(r'sardhar','Sardhar'),(r'dharampur','Dharampur'),(r'nagadka','Nagadka'),(r'dholera','Dholera'),(r'dholka','Dholka'),(r'\bmuli\b','Muli'),(r'sirpur|shripur','Sirpur'),(r'jagannath|\bpuri\b','Jagannath Puri'),(r'dhoraji','Dhoraji'),(r'kalvani','Kalvani'),(r'dwarka','Dwarka'),(r'limbdi|limdi','Limbdi'),(r'rajkot','Rajkot'),(r'jamnagar|navanagar','Jamnagar'),(r'mandvi','Mandvi'),(r'visnagar','Visnagar'),(r'\bkarjisan','Karjisan'),(r'vasna|vaso\b','Vaso'),(r'porbandar','Porbandar'),(r'jhinjhavadar|zinzavadar','Jhinjhavadar'),(r'bochasan','Bochasan'),(r'jhinjhar|jinjar','Jhinjhar'),(r'bhadra\b','Bhadra'),(r'dhamadka','Dhamadka'),(r'shekhpat','Shekhpat'),(r'khambhat|cambay','Khambhat'),(r'bhaichung|\bbharuch|broach','Bharuch')]]
GENERIC=re.compile(r'^(unnamed|unspecified|not stated|unknown|a village|village|on the road|road|forest|himalay|various|several|many|generic|none|n/a)',re.I)
def place_key(s):
    if not s: return None
    for rx,k in PLACEFIX:
        if rx.search(s): return k
    if GENERIC.match(s): return None
    m=re.findall(r"[A-Z][A-Za-z']+",re.sub(r'\([^)]*\)','',s))
    m=[w for w in m if w.lower() not in('the','near','village','river','house','temple','darbar','court','forest','road','between','and','of','from','to','kathiawar','gujarat','kutch','jhalawar','sorath','north','south','unnamed','lake','well','town','city')]
    if not m: return None
    return 'SK:'+_en_skel(m[0]) if len(_en_skel(m[0]))>1 else None
