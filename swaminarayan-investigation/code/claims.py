"""Claim-by-claim table (deliverable I). Statuses follow 00_protocol/PROTOCOL.md section 7."""
import csv
EF,PE,UR,UO,CO,DV='established fact','probable event','uncertain report','unexplained observation','contradicted','demonstrated violation'
R=[
('Persons, places, chronology',[
('Swaminarayan lived, led a large following in Gujarat and met Bishop Heber on 26 March 1825.',EF,'EXT001, EXT007, EXT008','Outside, independent, contemporary.'),
('He died at Gadhada on 1 June 1830, a Tuesday.',EF,'D18; EXT011; calendar check','Followers\' works agree; his death was known in Bombay by the September 1830 issue of a hostile mission paper.'),
('By January 1822 an outsider had been told that his followers entered "Sumadhee", in which "no wound or infliction produces the slightest effect, or pain".',EF,'EXT001 (Bombay Courier, 24 August 1822)','Establishes the reputation. The writer reports what others said, not something seen.'),
('Ardeshar was Kotwal of the suburbs of Surat from 1820 and of the city from 1821.',EF,'D14; EXT030, EXT033, EXT034, EXT039','Four accounts outside the movement\'s own books. The later ones may share a source.'),
('Memka and other villages of Wadhwan were ravaged in the wars of 1805-06.',EF,'EXT041, EXT042','Confirms the war, not a warning given beforehand.'),
('He was at Gadhada and felt the great earthquake of 16 June 1819.',PE,'D27; BH p. 242; HCS 19.26; EXT050, EXT051','The earthquake is certain. Two books place him at Gadhada; the hour fits, the lunar date in one of them is half a month out.','C45'),
('Followers were beaten, robbed and expelled in several towns.',PE,'D09; works read','Many tellers; no outside record of a particular case found.'),
('He was seriously ill more than once, and in his last months was treated and weakened.',PE,'D18; VC, NG, HCS, LC','Told against interest by followers.')]),
('Trance (samadhi)',[
('Numbers of people around him fell into deep trances in the first years after 1802, some publicly.',PE,'D01, D02, D07, D19; SS 24 (1818 or 1819); EXT001, EXT018, EXT020','The best-supported extraordinary element of the whole record.'),
('Ladkibai entered a trance and cried out that she was burning.',PE,'D03; Vachanamrut Gadhada I-25','He himself speaks of it in a dated discourse. Nothing physically anomalous is claimed.'),
('He offered the ruler of Gondal a trance of any length in a nailed chest, and the ruler let it drop.',UR,'D28; BY talk 42','One memoir; the author does not say that he was present. It is the only sealed test offered in the corpus, and it did not take place.','C47'),
('A trance could be induced at his look or word.',PE,'D01, D19','Consistent with suggestion and expectation; also reported of others (EXT018, comparators).'),
('Some people in trance were examined and no pulse could be felt.',PE,'D01, D19; NG pp. 74-75','At least eight works tell of it. One names the examiner, the physician Ramchandra; none preserves an examiner\'s own statement.'),
('In those people the circulation had stopped.',UO,'D01, D19','Not shown. In recorded samadhi an examiner has felt no pulse while the heart beat normally (Dutt 2025). The reports remain unexplained as described.'),
('Pulse experts and hostile men at Ahmedabad tested people in trance by touch, fire and blade.',UR,'D01; SJ 2.44','No name, no exact date, no statement from any of them. BC 49 does not describe this gathering.'),
('Sachchidanand was without breath for three days.',UR,'D07; BC 134','One line, no observer. He had long trances: that is probable.'),
('Muktanand opposed the trances and was won over by the trance of Santdas.',PE,'D02','Opposition and change of mind are told by many. His own book, the Dharmakhyan (1828 or 1829), praises the trances and mentions neither.'),
('Muktanand, the Satsangijivan, the Haridigvijay and Premanand write that he taught followers to withdraw pulse and breath at will.',EF,'DH 108-109 (1828 or 1829); SJ 2.8.36-44; HD 27.34-44; HK 37.44-63 (1854), page images read','That they write so is established. The first three texts depend on one another. All credit the trances to his grace.'),
('Hot coals were laid on people in trance who gave no sign.',PE,'D20','At least one version has the limb burnt (HLK 8.32): insensibility, not immunity.')]),
('Public and physical wonders',[
('He was at Surat and at Gadhada on 22 November 1824.',UR,'D37; HL 8.35.15-23; VA Gadhada II-62; HCS 27.92.24 (IMG79)','Two dates clash. Only a poem of 1889 makes a double presence of it, and its proof is the heading of the talk. One lost digit (12 written as 2) would remove the clash; that reading is a conjecture.','C69'),
('Dates in the works of his own monks contradict one another, and no author before 1889 calls such a clash a wonder.',EF,'D37; 05_analysis/date_test/clashes.csv','Holds for the works read. Seven clashes besides Surat and Gadhada were found; two more dissolved on reading.','C70'),
('He was present at Akha and Piplana at the same time.',UR,'D04; HD 27.52-62; SJ 2.9','Stated by one monk, who says that he wrote beside him. The Satsangijivan shares his verses here and has him go to one and then the other on the same day. One text was changed. The villages are about 2.8 km apart.'),
('Salt water became sweet for Lalji Suthar.',UO,'D05; BC 55, 134','First-person. The same water was not tasted by another person or at the same spot and time.'),
('A ball of light became three over Jetalpur on 14 April 1826.',UO,'D23; Vachanamrut Jetalpur 5','Told inside a dated discourse, one of the twelve outside the common 262. Fits a dividing fireball; none was found reported for that night in India.'),
('The three lights were Brahma, Vishnu and Shiva.',UR,'D23','His statement; nobody saw a figure in the dated discourse.'),
('Figures standing on the sea lifted and emptied Lakshmiram\'s ship.',UR,'D24; LC ch. 67','First-person, one observer in fear of death. Storm, broken mast and safe arrival: probable.'),
('Pranvallabh revived on the pyre.',UR,'D08; BC 137','Death was not established by any described test.'),
('Followers recovered after being poisoned.',UR,'D09; BC 135','Dose, substance and interval unknown.'),
('Jivram was saved at sea and came back when foretold.',UR,'D10; BC 136','Prediction told after the outcome.'),
('Kala held red-hot iron without injury.',UR,'D11; BC 137; EXT043, EXT044','Such ordeals were in use, and leaves protected the hand.'),
('Objects came back with people from trance.',UR,'D15; BC 138, 147','No one describes searching the person beforehand.'),
('An unlettered man recited the Vedas for days at Umreth.',UR,'D22','The earliest account of the visit (BC 56) has no recital.'),
('Followers died on days they had announced.',UO,'D21','Many tellers. No announcement survives in writing from before a death; intent, fasting and illness bear on it.'),
('Sachchidanand, at Gadhada, described the visit to Dharampur before news of it came.',UR,'D26; VC part 1 p. 338; HCS 16.28-29','A dated note is claimed in 1880 and has not been found. What he described did happen (BC 72; LC ch. 25-27), but a messenger and a letter had brought news to the same house.'),
('It rained at Kalatalav after he had said that it would if he left Tera.',PE,'D25; BY talk 58','First-person, by the monk beside him. He was watching the sky; no date or season is given.'),
('He foretold the earthquake of 1819, stopped it by a word, or set earthquakes off by striking the ground.',UR,'D27; GP story 5; HCS 19.26; RJ talk 11; AV talk 41','Each version is in one line of telling and they exclude each other. The two plainest accounts have none of it. An outsider wrote in January 1820 that men of all sects were claiming to have foretold it.','C46'),
('Santdas lived for six months in trance under stacked fodder at Tera.',CO,'D28; PL ch. 56 against BH pp. 98-101','Inserted into a passage that follows an older account without it; six months do not fit before the rite at Dabhan.','C48'),
('Santdas dived into a lake and came up at Badrikashram.',UR,'D29; HS 7.12, HC 89, NG 380, PL ch. 10, VC part 1','No one saw both ends. The place of the dive differs between the books; the fullest account describes a journey on foot.','C49'),
('He gave Kushalbai a rosary at Dabhasa while he was elsewhere.',UR,'D15; BC 138.42-51','The author has seen the rosary. Nobody else is said to have seen the giver, or to have known that she had no rosary before. The text does not say where he was that night.','C50'),
('A jujube of about a maund was fetched from Badrikashram in under four days and eaten at Gadhada.',UR,'D30; AV talk 139, two editions','The teller ate of it. Size and origin rest on the monk who brought it; no one else tells of it.','C51'),
('Jars of grain and a chest of bread did not run out in the famine of 1812-13.',UR,'D33; NG talk 383, RJ talks 42 and 117, GP 220 against HCS 15.7','The jars were sealed on his order. Only one is said to have been looked into. For Jiva Khachar\'s household the givers of the grain are named.','C59'),
('Gopalanand turned an eclipse of the Moon away at Vadodara.',UR,'D38; MJ 17; AK 709; 05_analysis/eclipses','Two late tellings, no date. In one he says himself that it will be seen in another continent. Seven eclipses of the right season fell in daytime.','C72'),
('The eclipse due on the day of Mulji Brahmachari\'s death waited until he had been cremated.',UR,'D38; AK 892 against MJ 32','Only in the later telling. On one of the two possible days a deep eclipse began at 12:53 anyway; on the other none was visible.','C73'),
('An eclipse of the Sun was total at Gadhada in his lifetime and made it dark at midday.',CO,'D38; LC ch. 29 against EXT059 and code/eclipses.py','The deepest one there covered 84 per cent of the diameter (14 April 1828).','C74'),
('An eclipse of the Moon described at Loya took place on 26 January 1823.',EF,'D38; BC 87.58; BH p. 283; HCS 24.62; EXT058','The eclipse and its darkness are fixed by calculation. That he was at Loya on that night rests on the books.','C75'),
('The headings of the Vachanamrut and the itineraries of two of his monks differ by two years on one whole round of stays.',EF,'D38; clashes.csv X11','Two rounds, or one set of dates is wrong. Not decided.','C76'),
('The moon, the stars and the river stood still at Panchala on 18 March 1821.',CO,'D31; LC ch. 59 against AV 162, NG 185, BH, VC, HLK, HCS','One guest says so. Others tell the same night without it or as a figure of speech; the record of the Earth\'s rotation has no such stop.','C52'),
('Spring came in bodily form at Sundariyana on 12 February 1826.',UR,'D31; HCS 28.91 against LC ch. 53, BH, VC','"I saw it with my own eyes" in one book; in another guest\'s book the merchants give the same gifts.','C53'),
('He visited Bhaga Doshi of Botad and the wife of Bechar at Gadhada in the cholera, against word that they had died, and both got well.',PE,'D32; HCS 19.24, RJ talks 85 and 113, NG talks 34 and 298, BH p. 209, AK talk 191','Several tellings of the same course; none by a patient or physician.','C54'),
('Bhaga Doshi and the wife of Bechar had died and were brought back to life.',CO,'D32; HLK 11.44 against HCS 19.24.31, RJ talk 113, AK talk 191; BH p. 209','For Bhaga three of five books have him alive on arrival. For the woman all three books have him say that she was alive.','C55'),
('A goldsmith\'s boy at Ahmedabad, a mother at Kariyani, a Brahmin\'s son and the servant Jesla were raised from the dead.',UR,'D32','No date, sign of death or interval. In one version of the first he says that the boy had fainted.','C56'),
('The god Indra came in person at Kalatalav and bowed to him.',CO,'D25; PL ch. 36 against BY talk 58','Added in a copy of an eyewitness account that does not have it.'),
('Umaiyabai\'s promise brought rain to Vadodara.',UR,'D13','Rain within a week of a monsoon dry spell is about a one-in-two event there (05_analysis/rain).'),
('Food multiplied at feasts.',UR,'reports typed food-multiplication','No quantity before and after is recorded by anyone present.')]),
('Foreknowledge and death',[
('He foretold his own death to followers in the last days.',PE,'D18; BC 160, SJ 5.68','He was gravely ill and said so.'),
('His body vanished in light and left no corpse.',CO,'D18; SJ 5.68.66-68 against BC 161.36-40','The Bhaktachintamani describes the washing, the procession and the burning of the body. The vanishing scene follows Bhagavata Purana 11.31.'),
('He chose the hour of his death and died by control over his body.',UR,'D18; BC 160-161, SJ 5.68','Claimed by followers. Months of illness are told in the same body of texts.'),
('Before the famine of 1812-13 he urged followers in several places to store grain.',PE,'D33; BH pp. 146 and 149, HCS 14.38 and 14.46, LC ch. 34, RJ talk 137, NG talks 54, 382 and 479, VC part 1 pp. 265 and 270, AK talk 93, GP 4 and 213','Eight books with different places and people. The letters that two of them mention have not been found.','C57'),
('He knew of that famine by means other than the signs open to all.',UR,'D33; EXT053, EXT054, EXT055','Scanty rain, refugees, locusts and a comet came first. In one book he gives the comet as the rule and says that it can fail.','C58'),
('Hamid Khan, Nawab of Junagadh, died on 26 February 1811.',EF,'EXT056 (dispatch of 9 March 1811), EXT057 (Tarikh-i-Sorath)','The Indian date in the one gives the same day as the other.','C60'),
('Swaminarayan was at Kariyana about that day and spoke there of the nawab as having come to him.',PE,'D34; VC part 1 p. 171, AK talk 274, RJ talk 15, NG talk 456; BH p. 128 and HCS 14.26 for the stay','Two books that do not tell the story have him there. The words differ.','C61'),
('He knew of the death of the nawab before news of it could reach him.',UR,'D34; RJ talk 15 against VC part 1 p. 171 and AK talk 274','One telling says that the hour was compared and agreed. It comes from a man who was there, through his nephew, some 75 years later or more. The oldest telling has only: it seemed to us that the nawab came to us.','C62'),
('Swaminarayan told several travellers that the stranger who had helped them on the road had been he himself.',PE,'D35; BC 132, 137, 142; HLK 11.20; AV talk 113; BH p. 335; NG talk 5; RJ talk 21','At least six books by different writers. In the books by men who had known him the traveller has told his tale first.','C63'),
('He knew details of such a journey before the traveller had told them.',UR,'D35; RJ talk 21; AK talks 993, 996','Only in books of about 1889 and later. Another version of the first story has the travellers tell him. The memoir of the monk of the other two does not have them; it shows him asking the same monk how another long journey went.','C64'),
('A traveller recognised him in the helper while he was there.',CO,'D35','In none of the stories with a later meeting; in several he asks why he was not recognised.','C65'),
('He, or a person he put into trance, told of hidden money or goods that nobody present was said to know of, and they were found.',UR,'D36; RJ talk 4, NG talk 122, AK talks 468 and 554, LC ch. 51, AV talk 67','All in late collections. Nobody is said to have asked the family first. The three books that tell the best one put the pot on two different sides of the tree.','C66'),
('On the way from Burhanpur a pilgrim threw a ring away, and he produced it at Gadhada or Vadtal.',UR,'D36; RJ talk 37, NG p. 404, AK talk 621 against BC 153, HLK 11.15','The two oldest books tell the same robbery and rescue without a ring and say that all goods were returned.','C67'),
('He told at Rajula that the goldsmith Nagdan had fallen into the sea and been saved, before Nagdan came home.',UR,'HL 8.41 (1889) against HLK 11.7.1-26 (1855-58)','The older book has the fall and the rescue and says that Nagdan told it himself after he came home. The foretelling stands only in the later one.','C71'),
('Any prediction is preserved in a document written before its outcome.',CO,'T7; D10, D13, D21; 05_analysis/case_search','Not one was found in what was read. Unread archives could change this.')]),
('Sayings against',[
('Works by followers have him say that he does not cure bodily disease, gives no one wealth or sons, and gives no wonders.',EF,'HCS 28.103.17; VC part 2 p. 520; NG pp. 292-293','That the works say so is established; the words themselves rest on them.'),
('He is quoted as saying that he did not know how to bring the dead to life, and that otherwise he would first have revived his own guru.',EF,'D32; HCS 10.26.9-10 (IMG72)','That the largest chronicle by a contemporary disciple says so is established; the words themselves rest on it. In the same scene he says that the man was not dead.','C68'),
('He turned down requests for a wonder, one of them from a British officer.',PE,'HCS 17.75; NG pp. 292-293; VC part 1 p. 165','Told by followers against the grain of their books.'),
('He said that he had shown many wonders and had now given them up, because they left no lasting conviction.',PE,'HCS 6.68.22-33','Told by a contemporary disciple writing from 1857, against the grain of the book. It is also a claim that wonders had been shown and could still be.'),
('On some occasions he did not know what was hidden or to come, and learned news by asking.',PE,'HCS 18.18-19; RJ pp. 221-222; LC pp. 205-206, 519-520','Told by followers.')]),
('The central question',[
('At least one act of his has been shown to conflict with a known physical or biological principle.','not demonstrated','All dossiers; 05_analysis/cumulative/filters.csv','No case passes all six gates.'),
('It has been shown that no such act occurred.','not demonstrated','02_census/unread_material.csv; D05, D24','Silence of the record leaves cases undetermined. It does not refute them.')]),
]
rows=[]; n=0   # claims added after 28 Dec 2026 17:20 UTC carry their number as a fifth item, so that older numbers never move
for g,L in R:
    for c,s,e,w,*no in L:
        if not no: n+=1
        rows.append((no[0] if no else f'C{n:02d}',g,c,s,e,w))
assert len({r[0] for r in rows})==len(rows); n=len(rows)
w=csv.writer(open('06_paper/claim_table.csv','w',encoding='utf8',newline=''),lineterminator='\n'); w.writerow(['claim_no','group','claim','status','evidence','what_limits_it']); w.writerows(rows)
import collections; c=collections.Counter(r[3] for r in rows)
o=['# Claim-by-claim table','','Status words are those of the protocol, section 7. "Established fact" can be a fact about what a source says; the wording of each claim shows which. The '+f"{sum(1 for _ in csv.reader(open('03_database/csv/events.csv',encoding='utf8')))-1:,}"+' catalogued events that are not examined one by one stand in `03_database/csv/events.csv` with the default status *uncertain report*.','','| Status | Claims |','|---|---|']+[f'| {k} | {c.get(k,0)} |' for k in(EF,PE,UO,UR,CO,DV,'not demonstrated')]+['']
for g,_ in R:
    o+=[f'## {g}','','| No. | Claim | Status | Evidence | What limits it |','|---|---|---|---|---|']+[f'| {r[0]} | {r[2]} | **{r[3]}** | {r[4]} | {r[5]} |' for r in rows if r[1]==g]+['']
open('06_paper/CLAIM_TABLE.md','w',encoding='utf8').write('\n'.join(o)); print(c,n)
