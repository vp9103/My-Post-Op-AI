import json,re,sys
RAW='/tmp/claude-0/s/753093350823/scratchpad/raw/comp/'
OUT='/tmp/claude-0/s/753093350823/scratchpad/work/comparators.jsonl'
IA='https://archive.org/details/'
def S(c,u,rl,q,f):
    global LAST
    if u is None: u=LAST
    LAST=u
    return dict(citation=c,url=u,read_level=rl,verbatim_short=q,raw_file=RAW+f if f else None)
P,FL,U='pass','fail','undetermined'
def G(*a):
    return {f'g{i+1}':{'result':r,'reason':t} for i,(r,t) in enumerate(a)}
C=[]
def case(id,fig,adm,title,date,claim,cls,es,prox,dd,ew,own,out,formal,ext,ordn,counter,gates,status,src):
    C.append(dict(id=id,figure=fig,admission=adm,case_title=title,date=date,claim=claim,**{'class':cls},earliest_source=es,proximity=prox,date_distance=dd,eyewitnesses_named=ew,own_accounts=own,outsiders_or_sceptics=out,formal_inquiry=formal,external_confirmation=ext,ordinary_explanations=ordn,counter_evidence=counter,gates=gates,status=status,sources=src))
OCRP='READ-OCR (targeted passages; rest keyword-searched)'
WEB='READ (web text; targeted passages)'
SEC='READ (secondary web page); the primary it cites was NOT opened'

# ---------- Ramakrishna
case('CMP-RK1','Ramakrishna','fixed','Samadhi with no pulse or heartbeat detected by physicians','c. 1885-86 (treatment for throat illness); exact day not given',
'In samadhi pulse and heartbeat ceased; a doctor with a stethoscope found none and the eyeball did not react to touch.','A3',
'Later disciple narratives: Saradananda, Lilaprasanga (serialised in Bengali in the early 20th c.; read in English translation) and Adbhutananda in Chetanananda (compilation). M.\'s diary-based Gospel places Sarkar at the bedside but, in the passages read, records pulse-taking only.',
'P3/P4','D3-D4',['Dr Mahendralal Sarkar (reported as examiner; own record not found)','Adbhutananda (Latu)','M. (Mahendranath Gupta)'],
'Adbhutananda (oral recollection, later written up by others); no statement by Sarkar found',
'Sarkar was a physician and not a disciple; his examination is reported only by disciples',
'None; a bedside examination without a protocol','None for absent heartbeat. Trance itself is well supported by many observers and photographs.',
['Faint or slow heartbeat missed by brief auscultation','Conflation of retellings: the versions disagree on who touched the eye','Lowered responsiveness in trance (explains insensitivity, not arrest)'],
'Ramakrishna repeatedly disclaimed powers. Saradananda says another doctor touched the eyeball; Adbhutananda says Sarkar did.',
G((P,'Trances and Sarkar\'s attendance are probable'),(FL,'No duration, instrument record, or repeat check is given'),(U,'Named doctor, but his own account was not found'),(FL,'Decades-later retellings that disagree in detail'),(FL,'Missed faint pulse is not excluded'),(U,'Brief undetected heartbeat does not in itself breach a principle; prolonged arrest would')),
'uncertain report',
[S('Saradananda, Sri Ramakrishna the Great Master (tr. Jagadananda)',IA+'sri-ramakrishna-the-great-master',OCRP,'found no sign of the functioning of his heart','sarada2.txt'),
 S('Chetanananda (ed.), Ramakrishna As We Saw Him (Adbhutananda)',IA+'ramakrishna-as-we-saw-him-swami-chetanananda',OCRP,'checked his pulse and felt no throbbing','chetanananda_aswesaw.txt'),
 S('M., The Gospel of Sri Ramakrishna (tr. Nikhilananda, 1944)',IA+'in.ernet.dli.2015.6187',OCRP,'But I cannot do those things.','gospel_nikhil.txt')])
case('CMP-RK2','Ramakrishna','fixed','Red and white flowers on one twig of a red hibiscus','c. 1850s-60s (undated in source)',
'After telling Mathur that God could make a red-flowering plant bear a white flower, he found both colours on one branch.','A3',
'Saradananda, Lilaprasanga','P4','D4',['Mathuranath Biswas (died before the account was written)'],'None','None','None','None',
['Bud sport (somatic mutation) or grafting: a known horticultural phenomenon'],'The same book describes the flowers once as on "the same twig" and once as on two twigs of one branch.',
G((U,'Single late narrative'),(FL,'No specimen or description of the plant\'s history'),(U,'Mathur named but left no account'),(FL,'About half a century later'),(FL,'Bud sports occur'),(FL,'No principle breached')),
'uncertain report',
[S('Saradananda, Sri Ramakrishna the Great Master',IA+'sri-ramakrishna-the-great-master',OCRP,'blossomed together in the same twig of a red china-rose plant','sarada2.txt')])

# ---------- Shirdi
case('CMP-SH1','Shirdi Sai Baba','fixed','Lamps burning all night on water','undated in the texts opened',
'Refused oil by shopkeepers, he filled the mosque lamps with water and they burned through the night.','A4',
'Dabholkar, Sai Satcharita ch. 5 (Marathi; read in Gunaji\'s English adaptation); signed first-person statements collected by Narasimhaswami, 1936','P1/P3','D4',
['Balakrishna R. Khairikar (70, 27 July 1936)','Chandrabai Borker (66, 1936)','Das Ganu reports "numerous villagers" (second-hand)'],
'Two brief first-person statements of seeing water used','None identified','None','None',
['Residual oil floating on water: an ordinary floating-wick lamp works this way; Borker herself mentions a remnant of oil mixed with water','Inference from seeing water poured, without testing the liquid','Shared, much-told story at collection date'],
'Neither eyewitness statement says the liquid was tested, the lamps watched all night, or oil excluded. Khairikar gives one sentence.',
G((U,'Two named witnesses say water was used; date unknown'),(FL,'Nobody checked for oil or recorded burning time'),(P,'Two named persons placed at Shirdi'),(FL,'The statements date from 1936; the event is undated and decades earlier'),(FL,'Oil film on water not excluded; one witness mentions oil'),(P,'Water is not a fuel')),
'uncertain report',
[S('Narasimhaswami, Devotees\' Experiences of Sri Sai Baba (statements 1936)',IA+'devoteesexperiencesofsrisaibababvnarasimhaswami_202004_801_d',OCRP,'I saw Baba using water instead of oil for his panthis (lamps).','devexp.txt'),
 S('Same, Chandrabai Borker',None,OCRP,'lamps with water, instead of oil, after drinking away the little remnant of oil mixed with some water','devexp.txt'),
 S('Dabholkar, Sai Satcharita (Gunaji tr.) ch. 5','https://archive.org/download/shrisaisatcharitathewonderfullifeandteachingsofshrisaibaba_202004_544_B/ShriSaiSatcharita-TheWonderfulLifeAndTeachingsOfShriSaiBaba_djvu.txt',OCRP,'the lamps began to burn and kept burning the whole night','satcharita_gunaji.txt')])
case('CMP-SH2','Shirdi Sai Baba','fixed','Three days apparently dead','1886 (as dated in source)',
'Breathing and pulse stopped for three days while Mhalsapati guarded the body; he then revived.','A4',
'Sai Satcharita chs. 43-44','P4','D4',['Mhalsapati (named; own signed account not found)'],'None found','"People" wanted an inquest; no official record located','None located','None',
['Shallow breathing or pulse not found by lay observers (illness, trance)','Growth in retelling'],'No medical examination; no police, inquest or village record found.',
G((U,'One book source about 40 years later'),(FL,'No criterion of death beyond lay pulse and breath'),(U,'Mhalsapati named, without his own account'),(FL,'About four decades'),(FL,'Undetected shallow breathing not excluded'),(P,'Circulatory arrest of three days is not survivable')),
'uncertain report',
[S('Sai Satcharita (Gunaji tr.) ch. 43','https://archive.org/download/shrisaisatcharitathewonderfullifeandteachingsofshrisaibaba_202004_544_B/ShriSaiSatcharita-TheWonderfulLifeAndTeachingsOfShriSaiBaba_djvu.txt',OCRP,'His breathing stopped, as well as His pulse.','satcharita_gunaji.txt')])
case('CMP-SH3','Shirdi Sai Baba','fixed','Foreknowledge of his death on Dasara 1918','1916 hints; death 15 October 1918',
'Two years before, he signalled Dasara as his day of death and told Ramachandra Patil that Tatya Patil would die then.','A2',
'Sai Satcharita ch. 42 and a devotee statement collected in the 1930s; both after the outcome','P3/P4','D3',['Ramachandra Dada Patil','Bala Shimpi (told in confidence)'],
'None from Ramachandra Patil found','None','None','The death date itself is well supported (letter of G. G. Narke dated 5 November 1918 is cited in the book); the prediction is not.',
['Retrospective interpretation of an outburst','Prediction kept secret until after the event'],
'As stated the prediction was wrong: Tatya, the person named, lived. The text itself resolves this as a hint "substituting Tatya\'s name for His".',
G((P,'Death on that day is well attested'),(FL,'No pre-outcome record'),(U,'Ramachandra Patil named only through others'),(FL,'All sources post-date the outcome'),(FL,'Hindsight fits, and the literal prediction failed'),(P,'Unavailable future information')),
'uncertain report (literal prediction contradicted)',
[S('Sai Satcharita (Gunaji tr.) ch. 42','https://archive.org/download/shrisaisatcharitathewonderfullifeandteachingsofshrisaibaba_202004_544_B/ShriSaiSatcharita-TheWonderfulLifeAndTeachingsOfShriSaiBaba_djvu.txt',OCRP,'gave a hint of His passing away, substituting Tatya\'s name for His','satcharita_gunaji.txt'),
 S('Narasimhaswami, Devotees\' Experiences',IA+'devoteesexperiencesofsrisaibababvnarasimhaswami_202004_801_d',OCRP,'Baba gave up the body and Tatya recovered.','devexp.txt')])
case('CMP-SH4','Shirdi Sai Baba','fixed','The Jamner conveyance','c. 1904-05',
'A liveried man with a tonga met the messenger at Jalgaon at 3 a.m., drove him to Jamner and vanished.','A3',
'Ramgir Bua\'s own statement, 1936; Satcharita ch. 33','P1','D4',['Ramgir Bua'],'Yes, a first-person statement about 30 years later','None','None',
'Another devotee reports that Chandorkar had not sent a carriage (second-hand)',['An ordinary hired or sent tonga that left while the messenger was away','Misunderstanding about who sent it'],
'The participant\'s own version is plainer than the book: the tonga "disappeared" while he was attending a call of nature.',
G((P,'Participant statement and book agree on the journey'),(FL,'Departure not observed'),(P,'Ramgir named and placed'),(FL,'About 30 years'),(FL,'Ordinary departure fits'),(FL,'An unobserved departure breaches nothing')),
'probable event; anomaly unsupported',
[S('Narasimhaswami, Devotees\' Experiences (Ramgir Bua)',IA+'devoteesexperiencesofsrisaibababvnarasimhaswami_202004_801_d',OCRP,'I attended my call of nature, the tonga and its driver disappeared.','devexp.txt'),
 S('Khaparde Shirdi diary, Dec. 1910 (blog excerpt), as contrast: a contemporaneous diary of ordinary detail','https://saiarathi.blogspot.com/2016/02/khaparde-1.html','READ (blog excerpts only; full diary not accessible)','The Sayin Saheb then said that he has not been well for the last two years & more','khap1.txt')])

# ---------- Sathya
case('CMP-SS1','Sathya Sai Baba','fixed','Stone vanishing from Osis\'s ring','1974',
'Sitting five or six feet away, Sai Baba told Osis to look at his ring; its enamel portrait stone had gone and the setting was undamaged.','A4',
'Osis and Haraldsson\'s own reports (1970s); read here in Haraldsson\'s 2017 encyclopedia article','P1','D1-D2 for the original papers (not opened); D4 for the text read',['Karlis Osis','Erlendur Haraldsson'],'Yes, by both investigators',
'Investigators were outsiders sympathetic to parapsychology','No controlled test; repeatedly refused','None',
['A prepared ring: it had come from Sai Baba and was never examined by a jeweller in the text read','Release or removal unnoticed between the last look and the announcement','Loss noticed only when attention was directed'],
'Controlled tests were refused on both visits. Against an easy dismissal: Haraldsson says he and two foreign visitors had seen the stone in place "moments before", and that nobody touched Osis. This is a retrospective summary; the original report was not opened.',
G((P,'Two named investigators report it'),(U,'Stone reported in place moments before, but by unaided observation and in a later summary'),(P,'Named and present'),(U,'Original papers not opened'),(U,'Undamaged setting is argued against accidental loss, but the maker\'s prior access is not excluded'),(P,'Conservation of matter')),
'unexplained observation',
[S('Haraldsson, "Sai Baba", Psi Encyclopedia (2017)','https://psi-encyclopedia.spr.ac.uk/articles/sai-baba','READ (web); eyewitness author, late summary','The frame and the notches that should have held the stone were undamaged.','psi_sai.txt'),
 S('Same',None,'READ (web)','again failed to persuade Sai Baba to participate in experiments','psi_sai.txt')])
case('CMP-SS2','Sathya Sai Baba','fixed','"Resurrection" of Walter Cowan','25 December 1971',
'Cowan died in a Madras hotel, was certified dead at hospital with ears and nose plugged, then was revived.','A4',
'Hislop (1973 article, later book)','P3','D2',['Elsie Cowan','John Hislop','treating doctors O. G. C. Vaz, B. Krishna Rau, R. S. Rajagopalan'],
'Elsie Cowan (devotee); letters from three treating doctors, 1988','The three doctors',
'Private inquiries by Haraldsson and by B. Premanand','None for death. Doctors confirm serious illness.',
['Severe cardiac illness with recovery; one doctor remembers a cardiac arrest reversed by standard resuscitation'],
'Three doctors deny the story. Judge Damodar Rao, named as having interviewed the doctor, denied to Haraldsson that he had investigated.',
G((P,'Illness and admission confirmed by doctors'),(FL,'The claimed certification of death is denied'),(FL,'The physician said to have certified death denies it'),(FL,'Doctors\' letters are 17 years later but agree on the main point'),(FL,'Record supports medical recovery'),(P,'Irreversibility of established death')),
'contradicted',
[S('Vaz to Premanand, 12 July 1988, reproduced in R. Priddy\'s hosted critique from Indian Skeptic 13 (1989)','https://mail.robertpriddy.com/saibaba-x/23/dbbook/3resur.htm','READ (web transcription; facsimile not seen)','At no stage had I pronounced him dead then or later.','priddy_resur.txt'),
 S('Krishna Rau to Premanand, 13 July 1988, same page',None,'READ (web transcription)','He had NOT at any time died in the medical terminology.','priddy_resur.txt')])
case('CMP-SS3','Sathya Sai Baba','fixed','"Resurrection" of V. Radhakrishna','1953 (as dated by Gokak)',
'A man dead for days, already decomposing, was restored.','A4','Daughter\'s diary (Vijaya Hemchand), called contemporaneous in the source; later books','P2','D1 for diary (quoted via Haraldsson)',
['Mrs Radhakrishna','Vijaya Hemchand','Raja of Venkatagiri'],'Diary extract; interviews','None medical','Haraldsson\'s interviews','None',
['Coma or delirium with recovery'],'The diary has him speaking incoherently the previous night. Dead time grows from about an hour, to 20 hours, to three days, to six days across versions. The Raja did not see him while "dead".',
G((P,'Severe illness and recovery'),(FL,'No criterion of death'),(P,'Diarist present'),(P,'Diary near-contemporary, if correctly described'),(FL,'The diary supports coma'),(P,'Irreversibility of established death')),
'contradicted (by the earliest record)',
[S('Diary of Vijaya Hemchand quoted via Haraldsson in critique hosted by R. Priddy','https://mail.robertpriddy.com/saibaba-x/23/dbbook/3resur.htm','READ (web; cited second-hand)','Our father was uttering the names of departed people','priddy_resur.txt')])
case('CMP-SS4','Sathya Sai Baba','fixed','Visit to a Kerala family while at Venkatagiri','1960s (date not fixed in text read)',
'He spent time with a family in Kerala on a day when he was a guest at Venkatagiri palace.','A4','Osis and Haraldsson (1976), via Haraldsson 2017','P3','D2-D3',
['Kerala family (named in the original study; paper not opened)'],'Interviewed, per Haraldsson','Investigators only','Private inquiry','Signature seen in the Venkatagiri guest book for the day: confirms attendance at one place only',
['Error about the date at the Kerala end','Impersonation'],'The two places were not timed by a common clock in the text read.',
G((U,'Interviews years later'),(FL,'Kerala date rests on memory'),(P,'Named witnesses in original study'),(FL,'Years later'),(FL,'Date error not excluded'),(P,'One body in two places')),
'uncertain report',
[S('Haraldsson, "Sai Baba", Psi Encyclopedia','https://psi-encyclopedia.spr.ac.uk/articles/sai-baba','READ (web)','in the guestbook of the Venkatagiri family on the day he appeared in Kerala','psi_sai.txt')])

case('CMP-SH5','Shirdi Sai Baba','fixed','Food sufficed for three times the guests','undated (a death anniversary of Balaji Newaskar)',
'With ash in covered vessels, food cooked for the invited number fed three times as many, with plenty left.','A4',
'Sai Satcharita ch. 35','P4','D?',['Mrs Newaskar','her mother-in-law'],'None found','None','None','None',
['Over-provision, normal at a feast','Smaller portions; numbers estimated by an anxious host','Vessels were kept covered, so quantities were not watched'],
'No count of guests, no weight of food, no informant named for the story.',
G((U,'Single narrative'),(FL,'No quantity before or after'),(U,'Subject named; the informant is not'),(FL,'Undated, written later'),(FL,'Over-provision fits'),(P,'Conservation of matter')),
'uncertain report',
[S('Sai Satcharita (Gunaji tr.) ch. 35','https://archive.org/download/shrisaisatcharitathewonderfullifeandteachingsofshrisaibaba_202004_544_B/ShriSaiSatcharita-TheWonderfulLifeAndTeachingsOfShriSaiBaba_djvu.txt',OCRP,'not only did the food suffice for all, but plenty of it remained after serving','satcharita_gunaji.txt')])
case('CMP-SS5','Sathya Sai Baba','fixed','Prediction that he would live 96 years','stated before; died 24 April 2011 aged 85',
'He was reported to have said several times that he would live to 96.','A2','Deccan Herald, April 2011 (the earlier printed discourses were not opened)','P5','D1',['R. Prabhakar Rao, former police chief (on the reinterpretation)'],'Devotees\' statements to the press','Newspaper reporter','None','The date of death is public',
['Ordinary failed prediction'],'He died at 85. Some devotees re-counted in lunar years.',
G((P,'Widely reported'),(FL,'Outcome did not match'),(P,'Press report'),(U,'Original dated statement not opened'),(FL,'Failed'),(P,'Unavailable future information')),
'prediction failed',
[S('Deccan Herald, "Baba didn\'t live for 96 years"','https://www.deccanherald.com/india/baba-didnt-live-96-years-2410074',WEB,'live for 96 years as he had predicted on several occasions','dh96.txt')])

# ---------- Joseph Smith
case('CMP-JS1','Joseph Smith','fixed','Elsa Johnson\'s arm','1831, Kirtland',
'A woman who could not raise her arm to her head was told to be whole and at once lifted it.','A3','A. S. Hayden, Early History of the Disciples (1875/76), a rival denomination','P4','D4',
['Elsa Johnson','Ezra Booth (present, per Hayden)'],'None found','Hayden was an outsider and calls it "well attested" while rejecting a miracle. Booth joined and soon left.',
'None','Outside source for the immediate improvement',['Rapid relief of pain-limited movement in a rheumatic joint by suggestion or shock, as Hayden himself proposed'],
'Booth\'s own 1831 letters (in Howe 1834), written after he left, do not mention the healing in a keyword search, and describe failed healings.',
G((P,'Reported by a hostile-side source'),(FL,'No diagnosis or examination'),(P,'Subject named'),(FL,'About 44 years'),(FL,'Suggestion fits'),(FL,'No principle breached')),
'probable event; anomaly unsupported',
[S('Hayden, Early History of the Disciples in the Western Reserve, p. 250',IA+'earlyhistoryofdi00hayd',OCRP,'I know not how better to explain the well attested fact','hayden_1875.txt'),
 S('Booth letters in Howe, Mormonism Unvailed (1834), pp. 189-190',IA+'MormonismUnvailed1834',OCRP,'A dead body, which had been retained above ground two or three days, under the expectation that the dead would be raised, was insensible to the voice of those who commanded it','howe_1834b.txt')])
case('CMP-JS2','Joseph Smith','fixed','Newel Knight lifted to the beams','April 1830, Colesville',
'After an exorcism, Knight\'s body rose until his shoulder and head pressed on the ceiling beams.','A4','Smith\'s history, drafted 1839 (read in volume A-1), quoting Knight','P1/P3','D2',
['Newel Knight','Joseph Smith','"eight or nine grown persons" unnamed'],'Knight\'s own words as quoted; his autobiography c. 1846 depends heavily on Smith\'s history','None who left an account','None','None',
['Subjective floating sensation: Knight says he did not know what was going on in the room','Standing or being held up in a low log house'],
'The narrative says the onlookers saw it but quotes none. No account within nine years found.',
G((P,'Visit and exorcism probable'),(FL,'No onlooker describes unsupported height'),(FL,'The only quoted observer was entranced'),(FL,'Nine years'),(FL,'Trance sensation fits'),(P,'Gravitation')),
'uncertain report',
[S('Joseph Smith Papers, History 1838-1856, vol. A-1, pp. 40-41','https://www.josephsmithpapers.org/paperSummary/history-1838-1856-volume-a-1-23-december-1805-30-august-1834?p=47',WEB,'my shoulder and head were pressing against the beams.','jsp_a1_47.txt'),
 S('Same',None,WEB,'I knew not what was going on in the room','jsp_a1_47.txt')])
case('CMP-JS3','Joseph Smith','fixed','Healing of the sick at Commerce and Montrose','22 July 1839',
'He commanded the sick to rise and they were healed, Elijah Fordham among them.','A3','Wilford Woodruff\'s journal entry for the day; Smith\'s journal kept by Mulholland','P1','D1',
['Wilford Woodruff','Elijah Fordham (subject)'],'Woodruff: journal 1839, then retellings 1857-1882','None found','None','The epidemic is confirmed: the editors cite Zina Huntington\'s recollection among others',
['Fluctuating fever: editors identify the epidemic as malaria','Exhortation and natural recovery'],
'Smith\'s own journal for the same weeks says some "were healed, others had not". The 1882 version adds that Fordham was speechless, with glazed eyes, "dying for an hour"; the 1839 entry says only that he rose from his bed.',
G((P,'Two contemporaneous diaries'),(FL,'No diagnosis or severity recorded at the time'),(P,'Woodruff present'),(P,'Same-day type entry; growth is measurable'),(FL,'Malarial remission fits'),(FL,'No principle breached')),
'established occasion; anomaly unsupported',
[S('Woodruff journal, 22 July 1839 (Wilford Woodruff Papers)','https://wilfordwoodruffpapers.org/day-in-the-life/1839-07-22',WEB,'Elder Eligah Fordham was one among the number & he with the rest of the sick rose from his bed','ww_day.txt'),
 S('Later version in Cowley, Wilford Woodruff (Gutenberg 47703)','https://www.gutenberg.org/files/47703/47703-0.txt',WEB,'Brother Fordham had been dying for an hour, and we expected each minute would be his last.','gut47703.txt'),
 S('Joseph Smith journal 1839, p. 9','https://www.josephsmithpapers.org/paper-summary/journal-1839/11',WEB,'some had faith enough and were healed, others had not','jsp_j1839_11.txt')])
case('CMP-JS4','Joseph Smith','fixed','The plates shown to the Eight Witnesses','June 1829',
'Eight men saw and handled plates "which have the appearance of gold". (The separate vision of the Three is A1.)','A3','Printed joint statement, 1830','P1','D1',
['Christian, Jacob, Peter Jr. and John Whitmer','Hiram Page','Joseph Sr., Hyrum and Samuel Smith'],'One joint statement, not separate accounts','None: relatives and close associates','None','None; object not available for examination',
['A manufactured set of metal plates','Handling under a cover or visionary seeing, as alleged in 1838'],
'Stephen Burnett (15 April 1838) reports Martin Harris saying the eight "never saw them & hesitated to sign". That is hostile hearsay.',
G((P,'Signed statement within a year'),(FL,'No assay, date, place or conditions'),(P,'Named'),(P,'Within a year'),(FL,'Manufacture not excluded'),(FL,'Metal plates breach nothing')),
'uncertain report',
[S('Testimony of Eight Witnesses, Book of Mormon (Gutenberg 17)','https://www.gutenberg.org/cache/epub/17/pg17.txt',WEB,'we did handle with our hands','bom_gut17.txt'),
 S('Burnett to Lyman Johnson, 15 April 1838, JS Letterbook 2, p. 64','https://www.josephsmithpapers.org/paper-summary/letterbook-2/69',WEB,'the eight witnesses never saw them & hesitated to sign that instrument for that reason, but were persuaded to do it','jsp_lb2_69.txt')])

# ---------- Baha'u'llah
case('CMP-BA1','Bahá\'u\'lláh','fixed','The miracle offered to the clergy of Baghdad','c. 1853-63',
'Asked for a miracle, he agreed if the clergy chose one and bound themselves in writing; they never replied.','A0','Mírzá Jawád\'s epitome (in Browne 1918); \'Abdu\'l-Bahá, Some Answered Questions (1908)','P4','D4',['Mullá Hasan (\'Amú), envoy'],
'None found from the envoy','Envoy described as an unbeliever; known only through Bahá\'í writers','None','None',['No anomaly is claimed'],
'The tradition itself teaches that miracles do not prove a mission to those who were absent.',
G((U,'Two in-group sources, likely related'),(FL,'Nothing was performed'),(U,'Envoy\'s own account absent'),(FL,'Decades'),(FL,'Not applicable: no event'),(FL,'No principle engaged')),
'no anomaly claimed',
[S('Some Answered Questions, ch. 22','https://reference.bahai.org/en/t/ab/SAQ/saq-22.html','READ (chapter)','they are still only proofs and arguments for those who are present when they are performed, and not for those who are absent','saq22.txt'),
 S('Mírzá Jawád in Browne, Materials for the Study of the Bábí Religion, p. 14',IA+'e.-g.-browne-materials-for-study-of-babi-religion-2','READ (passage)','complete this Proof to His creatures','browne_materials_1.txt')])
case('CMP-BA2','The Báb (forerunner; not Bahá\'u\'lláh)','related case','First volley at Tabriz','8-9 July 1850',
'A firing squad\'s first volleys missed; the Báb vanished in the smoke and was found unhurt.','A3','Sir Justin Sheil to Palmerston, 22 July 1850 (FO 60/152/88), not an eyewitness','P5/P7','D1',
['None who wrote directly in the sources opened'],'None opened','Sheil was a British diplomat','Diplomatic report','Outside confirmation that he was missing after the smoke cleared, with an ordinary cause stated',
['Bullets cut the suspension ropes; dense powder smoke','Aim taken first at his companion'],
'A comparative outline of the sources finds later accounts more miraculous: the companion dies or is wounded at the first volley in early versions and is unhurt in later ones. A hostile court account of his 1848 examination has him decline a requested miracle: "It is not in my power."',
G((P,'Early outside report agrees with the community\'s outline'),(FL,'No distance, count or ballistic detail'),(U,'Sheil was not present'),(P,'About two weeks'),(FL,'Severed ropes and smoke fit'),(FL,'Missing is unlikely, not impossible')),
'probable event; anomaly unsupported',
[S('Sheil, 22 July 1850, as quoted in Wikipedia "Execution of the Báb" (from Momen 1981)','https://en.wikipedia.org/wiki/Execution_of_the_B%C3%A1b',SEC,'The balls had broken the ropes by which he was bound','wiki_babexec.txt'),
 S('A Traveller\'s Narrative (tr. Browne 1891), Note M',IA+'in.ernet.dli.2015.530114',OCRP,'It is not in my power.','browne_tn2.txt'),
 S('Merrick, outline of Martyrdom of the Báb sources','https://bahai-library.com/merrick_martyrdom_bab_outline',WEB,'A tendency of later accounts of the execution is to be more miraculous and dramatic.','merrick_bab.txt')])

# ---------- Cupertino
case('CMP-JC1','Joseph of Cupertino','admitted','Raised a palm above his chair during cautery','August-September 1663, Osimo',
'The surgeon found him rapt, a palm above the seat, with a leg that could not be lowered, for about seven minutes; he knelt to check.','A4','Surgeon Francesco Pierpaoli\'s deposition in the canonisation process (1660s), quoted by Bernino (1722)','P1 quoted through P6','D2 for the deposition; D4 for the print read',
['Francesco Pierpaoli, surgeon','Giacinto Carosi, physician (named as present)','Father Silvestro Evangelista'],'Surgeon\'s sworn deposition, first person','Professional witness, but inside a Catholic process; no sceptic',
'Canonisation process with sworn depositions; Lambertini had served as Promoter of the Faith','None outside the process. The original process was not seen.',
['Rigid posture braced on the chair arms or legs in ecstasy','Small gap misjudged; no object passed beneath the body','Memory shaped by a process already seeking miracles'],
'Pastrovicchi (1753) reports this surgeon\'s amazement at the insensibility and does not mention elevation in the passage read.',
G((P,'Named clinicians at a datable treatment'),(FL,'He knelt to look but recorded no check of support'),(P,'Surgeon handling the leg'),(P,'Within a few years, if the deposition is as quoted'),(FL,'Rigid self-support is not excluded'),(P,'Gravitation')),
'unexplained observation',
[S('Bernino, Vita del Ven. P. Giuseppe da Copertino (1722), ch. XVII pp. 267-8',IA+'bub_gb_Yl3HoD565QwC',OCRP+'; raw OCR string','un palmo alto dalla detta Tedia','bernino_1722.txt'),
 S('Pastrovicchi, St Joseph of Copertino (1918 tr.), p. 114',IA+'StJosephOfCopertino',OCRP,'The surgeon marvelled much to see the servant of God, because of an ecstasy, insensible to the hot iron','pastrovicchi_1918.txt')])
case('CMP-JC2','Joseph of Cupertino','admitted','Backward flight before the Duke of Brunswick','c. 1649-1651, Assisi (sources opened give different years)',
'With a Lutheran prince secretly watching, he flew backward, kneeling, five paces and returned; next day he hung a palm above the altar step.','A4','Bernino 1722, citing the process','P4','D5 in the print read',
['Johann Friedrich of Brunswick','two counts, one Protestant'],'None by the prince found','Yes: a Lutheran prince and a Protestant count, by report',
'Canonisation process','The prince\'s conversion is supported; Cardinal Facchinetti\'s quoted deposition speaks of the conversion, not of a flight',
['Leaps with a cry, as Nickell argues','Growth in hagiography'],'No own account from the hostile witnesses was found: the outside corroboration covers the conversion only. Versions differ: Pastrovicchi and the Acta (via Thurston and Rickard) give the second-day elevation as about a quarter of an hour; the Bernino passage gives no duration.',
G((P,'Visit and conversion'),(FL,'No witness account of the motion opened'),(FL,'Hostile observers did not write, as far as found'),(FL,'About 70 years to the print read'),(FL,'Leap not excluded'),(P,'Gravitation')),
'uncertain report',
[S('Bernino 1722, ch. XII pp. 181-193',IA+'bub_gb_Yl3HoD565QwC',OCRP+'; raw OCR string','tro inginocchionc per cinque palli','bernino_1722.txt'),
 S('Nickell, "Secrets of \'The Flying Friar\'", Skeptical Inquirer 42(4), 2018','https://skepticalinquirer.org/2018/07/secrets-of-the-flying-friar-did-st-joseph-of-copertino-really-levitate/',WEB,'most dramatic aerial traverses were launched by a leap','nickell_flying_friar.txt'),
 S('Lambertini, De Servorum Dei Beatificatione III.xlix.9',IA+'bub_gb_HzUiPibiLfUC',OCRP+'; raw OCR string','ingentes volatus retulerunt de eo','lamb_bub_gb_HzUiPibiLfUC.txt')])

# ---------- Home
case('CMP-DH1','D. D. Home','admitted','Accordion and spring balance at Crookes\'s house','spring 1871, before 9 June (published 1 July 1871)',
'An accordion in a cage played without visible contact, and a board on a balance was pulled with no adequate visible force.','A4','Crookes, Quarterly Journal of Science, July 1871, from notes made at the time','P1','D1',
['William Crookes','William Huggins','E. W. Cox','Crookes\'s brother and an assistant'],'Yes: Crookes, plus published letters by Huggins and Cox','Huggins, astronomer, neutral',
'Private scientific experiment','Huggins confirms the report of what took place before him, but not the key moment',
['Hidden loop of thread attached to the balance apparatus (Podmore, who admits it is hard to see how such observers were repeatedly deceived)','Conditions suggested or altered by Home; dim light','Errors of observation at the key moments'],
'Huggins did not see the hand leave the accordion. Crookes reports a St Petersburg committee and some of his own sittings with negative results.',
G((P,'Notes and letters by several named scientists'),(U,'Instrumental record exists; continuous control of hands is not documented by an independent observer'),(P,'Named, expert, present'),(P,'Published within weeks'),(U,'Podmore\'s thread hypothesis has no direct evidence but is not excluded'),(P,'Force without a source')),
'unexplained observation',
[S('Huggins to Crookes, 9 June 1871, in Crookes, Researches (1874), pp. 17-18',IA+'researchesinphen00croo',OCRP,'I express no opinion as to the cause of the phenomena which took place','crookes_1874b.txt'),
 S('Crookes, Researches (1874)',IA+'researchesinphe02croogoog',OCRP,'I have now given a plain unvarnished statement of the facts','crookes_1874d.txt')])
case('CMP-DH2','D. D. Home','admitted','Out of one window and in at another','16 December 1868, London',
'Home floated between two third-floor windows about 85 ft up (Lindsay\'s figure).','A4','Adare\'s account written soon after (printed privately, quoted by Podmore); Lindsay to the Dialectical Society, 1869','P1','D1-D2',
['Lord Adare','Lord Lindsay (Master of Lindsay)','Captain Charles Wynne'],'Yes, three; Wynne only in an 1877 letter','All were friends of Home','Lindsay testified to the Dialectical Society committee, 1869','None',
['Stepping or climbing between ledges 19 inches deep in near darkness','Suggestion: Lindsay says a voice told him what Home would do and that he told the company beforehand'],
'Lindsay had his back to the window and saw a shadow. He later wrote that the moon shone full into the room; my calculation gives a two-to-three-day-old moon that set at about 18:26 UT that evening. Adare says it was too dark to see how Home was supported. The ledges are an inch and a half wide in Lindsay\'s 1869 evidence, about a foot in his 1871 letter, and nineteen inches in Adare\'s account.',
G((P,'Three witnesses agree Home went out and came in'),(FL,'Nobody saw the crossing or the support'),(P,'Named and present'),(P,'Within weeks to months'),(FL,'Ledges, darkness and announcement favour an ordinary crossing'),(P,'Gravitation')),
'probable event; levitation unsupported (one supporting detail contradicted by astronomy)',
[S('Adare, quoted in Podmore, Modern Spiritualism II (1902), p. 256',IA+'modernspirituali02podmiala',OCRP,'It was so dark I could not see clearly how he was supported outside.','podmore_v2.txt'),
 S('Lindsay in Report of the London Dialectical Society, p. 214',IA+'b20424966',OCRP,'not see it, for I sat with my back','dialectical_1873.txt'),
 S('Dialectical Society Sub-committee No. 5 (four sittings with Home), p. 47',IA+'b20424966',OCRP,'the manifestations were of the most trifling character','dialectical_1873.txt')])

# ---------- Saint-Medard
case('CMP-SM1','Convulsionnaires of Saint-Médard','admitted','Marie Sonnet, "the Salamander"','12 May 1736, Paris',
'She lay suspended over a violent fire, four times, 36 minutes in all, and the sheet round her did not burn.','A4','Certificate signed the same evening by eleven people','P1','D1',
['Carré de Montgeron','Armand Arouet (Voltaire\'s brother)','Milord Edouard de Rumond de Perth','Desvernays','Jourdan','Boindin','Pigeon','Villot','Cornet','two Archambaults'],'One joint certificate',
'The hostile author of Vains efforts (1738), as answered by Montgeron, conceded the display','None of this event','The display was conceded by an opponent; heat was not measured by anyone',
['Heat falls quickly to the side of and above a hearth; the two stools stood at the sides (iron, according to Montgeron)','Bouts averaged nine minutes, with intervals','Damp sheet (not checked)'],
'No distance, temperature or fabric examination. The certificate, which Montgeron signed, says she had no clothes under the sheet ("n\'ayant pas d\'habits"); his later reply says she always kept a corset, petticoat and stockings.',
G((P,'Same-day signed certificate and hostile concession'),(FL,'Distance and temperature not recorded'),(P,'Eleven named persons'),(P,'Same evening'),(FL,'Geometry, intervals and damp cloth not excluded'),(U,'Whether combustion or burn thresholds were reached cannot be computed')),
'unexplained observation',
[S('Certificate in Mathieu, Histoire des miraculés et convulsionnaires (1864), pp. 262-265',IA+'bub_gb_kfFJ0YJO_YQC',OCRP,'de trente-six minutes en cette situation','mathieu_1864.txt')])
case('CMP-SM2','Convulsionnaires of Saint-Médard','admitted','Mlle Coirin\'s breast','August 1731, Nanterre',
'A breast "cancer" of 15 years, with the nipple lost, healed within weeks and a new nipple formed.','A4','Certificate of surgeon Br. Antoine Seguier, 7 October (1731 as I read the damaged date), printed by Montgeron 1737/39','P1','D1',
['Antoine Seguier, surgeon','Souchay, court surgeon (1733)','family and neighbours'],'Yes, notarised','None among those who saw the lesion; the treating surgeon Boulant declined to certify',
'No inquiry into this cure found','None',['Chronic ulcer or abscess with retraction; no tissue diagnosis was possible','Scar contraction mistaken for a new nipple, or an earlier mistake about the loss'],
'All documents were gathered after the cure by an advocate of the cause. Figuier (1860) says relapses in the movement were concealed.',
G((P,'Improvement attested by surgeons'),(FL,'No pre-cure record; histology did not exist'),(P,'Surgeon saw both states, by his own statement'),(P,'Within two months'),(FL,'Misdiagnosis not excluded'),(P,'Adult humans do not regrow a lost nipple')),
'unexplained observation',
[S('Seguier certificate in Montgeron, La vérité des miracles I (1739 ed.)',IA+'laveritdesmira01mont',OCRP+'; raw OCR string','le bout d\'un fein tombé','montgeron_1739_v1.txt'),
 S('Royal ordinance of 27 January 1732 (doctors on the convulsions, not on this cure), in Mathieu pp. 218-219',IA+'bub_gb_kfFJ0YJO_YQC',OCRP,'ments n’ont rien de convulsif ni « de surnaturel','mathieu_1864.txt')])

# ---------- Haridas
case('CMP-HF1','Haridas the fakir','admitted','Burial at Lahore','1837',
'He was buried alive for about six weeks under seal and guard, and revived.','A4','Dr McGregor\'s account (appendix to a medical topography of Ludhiana, quoted by Osborne 1840); Wade\'s narrative (1845, in Braid 1850)','P1 for the disinterment','D1-D2 (McGregor), D2 (Wade)',
['Claude Wade, British agent','Dr McGregor, Horse Artillery','General Ventura','Ranjit Singh'],'Yes: Wade and McGregor','Yes: British officials and a physician, not followers','None formal; a sceptical ruler set the guard',
'Outsiders saw the exhumation and examined the man. Of the two who wrote, Wade says he missed the burial and McGregor does not claim to have seen it. Osborne says General Ventura did the burying, but no statement by Ventura was found.',
['Substitution, tunnel or access by confederates','Entry shortly before opening: he breathed strongly when the wax plug came out, and was above normal temperature','Some days of fasting and slowed breathing'],
'Wade arrived hours after the burial. McGregor found him in "rude health". In June 1838 Osborne\'s party offered controlled conditions; the fakir insisted on duplicate keys and seals "where they would have been perfectly useless", and no trial took place. The duration grew from six weeks to ten months in Osborne\'s book.',
G((P,'Several outside witnesses to the opening'),(FL,'No first-hand outside account of the interment, and no continuous sight of the vault'),(P,'Named officials present at exhumation'),(P,'Within a few years, two authors'),(FL,'Warmth, vigour and refusal of controls support access or late entry'),(P,'Survival for 40 days without air or water')),
'unexplained observation, with positive support for an ordinary route',
[S('McGregor in Osborne, Court and Camp of Runjeet Sing (1840), pp. 130-136',IA+'courtcampofrunje00osboiala',OCRP,'the man breathed strongly through it','osborne_1840.txt'),
 S('Osborne 1840, p. 173',IA+'courtcampofrunje00osboiala',OCRP,'insisted that he must have a duplicate key to each lock','osborne_1840.txt'),
 S('Wade in Braid, Observations on Trance (1850), p. 10',IA+'b21948252',OCRP,'did not, consequently, witness that part of the phenomenon','braid_1850.txt')])
case('CMP-HF2','Haridas the fakir','admitted (identity with Haridas not proved in Boileau\'s text)','Burial at Jaisalmer','disinterred 1 April 1835',
'He was buried a month and taken out alive.','A4','Boileau, Personal Narrative (1837)','P2','D2',['A. H. E. Boileau','Lt Trevelyan','Munshi Saadut Ali'],'Yes: Boileau saw him afterwards','Yes','None','Confirms his presence after exhumation only',
['Access or late entry during the month'],'Boileau believed it genuine but did not see the removal; his munshi arrived for the opening of the shroud.',
G((P,'Outside observer the same day'),(FL,'Neither burial nor removal seen by Boileau'),(P,'Named'),(P,'Two years'),(FL,'Access not excluded'),(P,'Survival without air or water')),
'unexplained observation',
[S('Boileau, Tour through Rajwara in 1835 (1837), pp. 41-44',IA+'in.ernet.dli.2015.41906',OCRP,'I firmly believe there is no imposture in the case','boileau_1837.txt')])

# ---------- Palladino
case('CMP-EP1','Eusapia Palladino','admitted','Table levitations at Naples','November-December 1908',
'Tables rose clear of the floor while three experienced investigators controlled her hands and feet.','A4','Dictated notes by Feilding, Baggally and Carrington; here from Carrington (1909)','P1','D1',
['Everard Feilding','W. W. Baggally','Hereward Carrington'],'Yes, notes made during the sittings','Yes: investigators expecting fraud','Committee for the Society for Psychical Research','Their own instruments and controls only',
['Foot or hand release, for which there is direct proof on other occasions'],
'Fraud was detected repeatedly at Cambridge in 1895, and in New York in 1910 observers hidden by Dickinson Miller reported tricks with feet and hands. Carrington admits attempted substitution at Naples when control was relaxed.',
G((P,'Notes made at the time'),(U,'Controls recorded in detail, but by feel and in varying light'),(P,'Named, expert, present'),(P,'Same day'),(FL,'Proven use of the same trick under other observers'),(P,'Force without a source')),
'unexplained observation, with proven fraud on other occasions',
[S('Carrington, Eusapia Palladino and Her Phenomena (1909), pp. 166-167',IA+'eusapiapalladino00carr',OCRP,'were the result of some force or forces as yet unknown','carrington_eusapia.txt'),
 S('Same, p. 53 (Cambridge 1895)',IA+'eusapiapalladino00carr',OCRP,'fraud was detected in actual operation again and again','carrington_eusapia.txt'),
 S('Columbia Magazine on the 1910 sittings','https://magazine.columbia.edu/article/real-ghostbusters-columbia',SEC,'shrewdly and subtly used her feet, hands, and breath to achieve desired effects','columbia.txt')])

# ---------- Pio
case('CMP-PP1','Padre Pio','admitted','Stigmata','from 20 September 1918',
'Wounds in hands, feet and side persisted for decades without healing or infection.','A3','Letters of 1918; medical reports 1919-20; Holy Office visitation 1921 (Rossi)','P1','D1',
['Prof. Bignami','Dr Giorgio Festa','Bishop Raffaele Rossi'],'Yes: sworn answers, 1921','Yes: Bignami, a sceptical professor of pathology','Holy Office visitation 1921; Holy Office declaration 1923 that a supernatural origin was not established',
'The lesions are confirmed; their origin is not',['Chemical or mechanical maintenance: requests for carbolic acid are documented and he gave a medical reason','Artefactual lesions with iodine, which he admitted using','Suggestion'],
'He told Rossi that he had used iodine and that the marks varied in visibility. Rossi leaned towards a supernatural cause; the Holy Office declined to affirm one.',
G((P,'Seen by physicians and a visitator'),(FL,'Bignami bandaged the wounds but, in the account read, the dressings were removed because of bleeding; no completed sealed trial found'),(P,'Named physicians'),(P,'Within a year or two'),(FL,'Self-maintenance has positive but inconclusive support'),(FL,'Skin lesions breach nothing')),
'established lesions; anomaly unsupported',
[S('Rossi visitation, quoted on caccioppoli.com from Castelli (2011)','https://caccioppoli.com/7%20Inquisition.html',SEC,'On the wounds I used iodine every once in a while','pio_inq.txt'),
 S('Thurston, Physical Phenomena of Mysticism (1952), on the Holy Office finding',IA+'in.gov.ignca.7290','READ-OCR (poor OCR; passage)','to hold a formal investigation, and the conclusion','thurston_1952.txt')])
case('CMP-PP2','Padre Pio','admitted','Bilocation','1905-1968, many reports',
'He was seen and spoken to in distant places while at San Giovanni Rotondo.','A4','His own note, dated February 1905 (known from later publication); sworn answers, 1921','P1','D1 for the note as claimed',
['Padre Pio','Bishop Alfredo Viola','Archbishop Antonio Barbieri'],'Yes: his own sworn answer is an account of experience','None found who timed both places','Rossi put the question in 1921','None',
['Vivid imagery or dream','Mistaken identity','Later harmonisation'],
'Under oath he did not claim bodily presence. In the 1941 Uruguay case Barbieri heard a knock and a voice at the door; in the version read nobody identifies the speaker by sight.',
G((U,'Many late reports'),(FL,'No case found with both places timed'),(FL,'The best-placed witness, himself, did not assert bodily presence'),(FL,'Mostly years later'),(FL,'Inner experience fits his own words'),(P,'One body in two places')),
'uncertain report',
[S('Sworn answer to Rossi, June 1921, quoted on caccioppoli.com from Castelli','https://www.caccioppoli.com/12%20Bilocation.html',SEC,'I do not know if I was there with my body, or without it.','pio_biloc.txt')])

# ---------- Neumann
case('CMP-TN1','Therese Neumann','admitted','Fortnight\'s watched fast at Konnersreuth','14-29 July 1927',
'Four sworn nursing sisters under Dr Seidl saw no food or drink taken beyond the Host and about 45 cc of water; weight ended where it began.','A4','Sisters\' sworn records; Prof. Ewald\'s pamphlet (1927), quoted by Hynek (1932)','P1 quoted by P6','D1',
['Dr Seidl','Prof. G. Ewald','four Franciscan sisters'],'Sworn depositions (not seen)','Ewald, sceptical of a supernatural cause, was not among the constant watchers','Diocesan inquiry','Contemporary weights were recorded',
['Undetected drinking or eating in the family home','Weighing errors'],
'Her weight went 55, 51, 54, 52.5, 55 kg. A gain of 3 kg in four days with under 0.1 kg of recorded intake would break conservation of mass, so intake or scale error is more likely than fasting. Acetone in the urine suggests real food restriction. Ewald called for observation in a neutral clinic; it was not done.',
G((P,'Diocesan inquiry with dated records'),(U,'Watch was continuous by report, but the weights show that intake or the scale was not controlled'),(P,'Named and sworn'),(P,'Same year'),(FL,'The record\'s own weights point to unrecorded intake or error'),(P,'Conservation of mass; water requirement')),
'unexplained observation, internally contradicted',
[S('Hynek, Konnersreuth (1932), p. 61',IA+'konnersreuthmedi00rwhy',OCRP,'she was already fifty-four kilograms, in other words she had gained three kilograms','hynek_1932.txt'),
 S('Same, p. 58, quoting the Bishop of Ratisbon\'s report',IA+'konnersreuthmedi00rwhy',OCRP,'she was never found taking food or drink, nor even trying to do so','hynek_1932.txt')])

# ---------- Reference events
case('CMP-RF1','Madras Brahmin ("sitting in the air")','not admitted (fails b: eyewitness unnamed); calibration case','Sitting in the air at Madras','1828-29',
'He sat four feet up with one hand touching a crutch, for 12 minutes, and for 40 before the Governor.','A4','Asiatic Journal, March 1829, from a Calcutta paper','P1 (unnamed eyewitness)','D1',['None named'],'Unnamed eyewitness','Yes: British residents','None','The appearance was confirmed by outsiders',
['Metal rod through the bamboo and sleeve to a hidden seat, proposed in the Calcutta Government Gazette in 1829'],
'The same journal, after his death, rejected that solution as not matching the drawing and called the feat "altogether inexplicable". Later stage versions used a hidden iron support.',
G((P,'Press reports within weeks'),(FL,'A blanket hid the set-up and descent'),(FL,'Unnamed'),(P,'Within a year'),(FL,'A hidden support is known to reproduce it'),(P,'Gravitation')),
'illusion (probable)',
[S('Asiatic Journal 27 (March 1829), pp. 339-340',IA+'in.ernet.dli.2015.32575',OCRP,'It is simply a rod of metal','asiatic_1829_v27.txt'),
 S('Same volume (May 1829), p. 597',IA+'in.ernet.dli.2015.32575',OCRP,'he has carried his secret to the grave','asiatic_1829_v27.txt')])
case('CMP-RF2','Pieter De Rudder (Lourdes cure claimed at Oostakker)','reference event, not a figure','Instant union of a fractured leg','7 April 1875',
'An open fracture of eight years, with bone ends 3 cm apart, united at once.','A4','Statement signed 25 April 1875 by neighbours','P1/P2','D1',['Jules and Edouard Van Hooren','Marie Wittizacle (listed as a signatory by Bertrin; the photographed certificate lacks her signature, per De Meester)','Dr Van Hoestenberghe'],
'Yes','A freethinking interpreter took part in the 1892-93 inquiry, by report','Royer inquiry 1892-93; bones exhumed 1899; episcopal recognition 1908','Bones confirm a healed fracture, not when it healed',
['Healing before the pilgrimage','Doctor\'s memory reshaped after 17 years'],
'Per the page read, the doctor\'s letters of 1875, lost during the canonical inquiry and found in 1956, say that he saw the leg once, more than three years before. In 1892 and 1907 he claimed recent and repeated examinations.',
G((P,'Fracture and recovery established'),(FL,'No physician recorded the open wound just before'),(U,'Neighbours, not clinicians, for the decisive day'),(P,'18 days for the neighbours\' statement'),(FL,'Earlier healing not excluded; the medical witness is contradicted by his own letters'),(P,'Bone does not bridge a gap in hours')),
'uncertain report (key medical testimony contradicted)',
[S('Bertrin, Histoire critique des événements de Lourdes (1909 printing), pp. 244-262',IA+'histoirecritique00bertuoft',OCRP,'les deux parties de l\'os rompu perçaient la peau','bertrin_1909.txt'),
 S('Wikipedia, "Pieter De Rudder" (citing De Meester 1957)','https://en.wikipedia.org/wiki/Pieter_De_Rudder',SEC,'says he saw the leg only once, more than three years before the pilgrimage','wiki_rudder.txt')])
case('CMP-RF3','Fátima, 13 October 1917','reference event, not a figure','The sun "dancing"','13 October 1917',
'A crowd of tens of thousands saw the sun spin and move at a time announced in advance.','A4','Avelino de Almeida, O Século, 15 October 1917, and a later article read here in translation','P1','D1',['Avelino de Almeida','many others'],'Yes','Yes: a journalist on an anticlerical paper','Diocesan inquiry (documents not opened)','The appearance was confirmed by outsiders; motion of the sun is excluded by the absence of any wider observation',
['After-images and retinal bleaching from sun-gazing','Thin moving cloud','Expectation'],'Not everyone saw it, and witnesses disagree on what they saw (Schwebel, quoted).',
G((P,'Mass attendance'),(FL,'No instrument or fixed reference'),(P,'Named outsiders'),(P,'Two days'),(FL,'Optical and visual causes fit'),(P,'Solar motion')),
'established occasion; solar motion excluded; appearance has ordinary candidates',
[S('Almeida, translated by Catholic Translator','https://catholictranslator.substack.com/p/an-unbiased-account-of-the-miracle','READ (web translation; original not seen)','appears and begins dancing in a violent and convulsive ballet','almeida.txt'),
 S('Schwebel quoted in Wikipedia "Miracle of the Sun"','https://en.wikipedia.org/wiki/Miracle_of_the_Sun',SEC,'Not only did all those present not see the phenomenon','wiki_fatima.txt')])
case('CMP-RF4','Zeitoun, Cairo','reference event, not a figure','Luminous figure on a church','1968-71',
'Crowds of Muslims and Christians saw a luminous woman on the roof.','A3','Press and church statements, April-May 1968','P5','D1',['Cynthia Nelson, anthropologist (saw only lights)'],'Nelson\'s field report (via Wikipedia)','Yes','Church committee; the police finding could not be traced to a document by one researcher','Lights confirmed; identity not',
['Reflected or projected light','Expectation in crowds'],'Nelson went several times and saw nothing identifiable as Mary.',
G((P,'Mass attendance'),(FL,'No measurement or roof access'),(U,'Outsider named, but saw no figure'),(P,'Within weeks'),(FL,'Lights and suggestion not excluded'),(FL,'A light on a roof breaches nothing')),
'established occasion; anomaly unsupported',
[S('Wikipedia, "Our Lady of Zeitoun"','https://en.wikipedia.org/wiki/Our_Lady_of_Zeitoun',SEC,'Nelson did not see anything that could be identified clearly as such','wiki_zeitoun.txt')])
case('CMP-RF5','Sarah Jacob, "the Welsh fasting girl"','not admitted as a figure (no acting religious claimant); control case','A fast that passed one watch and failed the next','1869',
'She lived many months without food.','A4','Newspaper letters and Dr Fowler\'s book (1871), quoted by Thurston','P1 quoted by P6','D1-D2',['James Harris Davies, medical student','Dr Lewis','Dr Hughes'],'Watchers\' depositions','Yes: a sceptical watcher','Two watches, 1869','The second, stricter watch refuted it',
['Covert feeding'],'After the first fortnight a sceptical watcher swore that nothing had been given. Under hospital nurses in December 1869 she died within about eight days.',
G((P,'Documented'),(P,'Second watch controlled access'),(P,'Nurses\' diary'),(P,'Contemporary'),(FL,'Covert feeding supported by post-mortem opinion'),(P,'Water and energy requirement')),
'contradicted',
[S('Thurston, Physical Phenomena of Mysticism (1952), pp. 366-370',IA+'in.gov.ignca.7290','READ-OCR (poor OCR; passage)','and about three p.m. she died','thurston_1952.txt')])


EF,PE,UR,UO,CO='established fact','probable event','uncertain report','unexplained observation','contradicted'
ST={'CMP-RK1':(PE,UR),'CMP-RK2':(UR,UR),'CMP-SH1':(UR,UR),'CMP-SH2':(UR,UR),'CMP-SH3':(PE,UR),'CMP-SH4':(PE,UR),
'CMP-SH5':(UR,UR),'CMP-SS5':(PE,CO),'CMP-SS1':(PE,UO),'CMP-SS2':(EF,CO),'CMP-SS3':(PE,CO),'CMP-SS4':(UR,UR),'CMP-JS1':(PE,UR),'CMP-JS2':(PE,UR),'CMP-JS3':(EF,UR),'CMP-JS4':(PE,UR),
'CMP-BA1':(UR,'not applicable'),'CMP-BA2':(PE,UR),'CMP-JC1':(PE,UO),'CMP-JC2':(PE,UR),'CMP-DH1':(EF,UO),'CMP-DH2':(PE,UR),
'CMP-SM1':(EF,UO),'CMP-SM2':(PE,UR),'CMP-HF1':(EF,UO),'CMP-HF2':(PE,UR),'CMP-EP1':(EF,UO),'CMP-PP1':(EF,UO),'CMP-PP2':(UR,UR),
'CMP-TN1':(EF,UO),'CMP-RF1':(EF,UR),'CMP-RF2':(PE,UR),'CMP-RF3':(EF,CO),'CMP-RF4':(EF,UO),'CMP-RF5':(EF,CO)}
assert set(ST)=={c['id'] for c in C}
for c in C:
    c['status_note']=c.pop('status'); c['status_occasion'],c['status_anomaly']=ST[c['id']]
    c['proximity_note']=c['proximity']; c['proximity']=re.findall(r'P[1-7]',c['proximity'])[0]
    c['date_distance_note']=c['date_distance']; c['date_distance']=re.findall(r'D[1-5?]',c['date_distance'])[0]
    c['coder']='single AI coder, one pass; no independent recoding'
    fs=[k for k,v in c['gates'].items() if v['result']=='fail']; c['gates_failed']=fs

# verify
ok=bad=0; cache={}
def norm(s): return re.sub(r'\s+',' ',s).strip()
def dehy(s): return re.sub(r'(\w)[-¬] (?=\w)',r'\1',s)
for c in C:
    for s in c['sources']:
        f=s['raw_file']
        if f not in cache:
            t=norm(open(f,errors='replace').read()); cache[f]=(t,dehy(t))
        q=norm(s['verbatim_short']); a,b=cache[f]
        if q in a: s['quote_check']='exact match in raw text'
        elif q in b or dehy(q) in b: s['quote_check']='match after joining line-end hyphens'
        else:
            s['quote_check']='NOT FOUND'; bad+=1; print('BAD',c['id'],f.split('/')[-1],'|',q[:90]); continue
        ok+=1
assert len({c['id'] for c in C})==len(C)
with open(OUT,'w') as o:
    for c in C: o.write(json.dumps(c,ensure_ascii=False)+'\n')
print(len(C),'cases;',ok,'quotes ok;',bad,'bad')
from collections import Counter
print(Counter(c['class'] for c in C)); print(Counter(c['status_anomaly'] for c in C)); print(sum(c['gates']['g5']['result']=='undetermined' for c in C),'g5 undetermined');print([(c['id'],c['gates_failed']) for c in C if c['class']=='A4']); 
for i in range(1,7): print('g%d'%i,Counter(c['gates']['g%d'%i]['result'] for c in C))
print([c['id'] for c in C if all(v['result']=='pass' for v in c['gates'].values())])
