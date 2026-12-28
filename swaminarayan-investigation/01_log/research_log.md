# Research log (UTC)

## 2026-12-28
- 08:19 Session opened. Repository empty; it is a **public** GitHub repository, so only short quotations, locators, URLs and hashes are committed.
- 08:20–08:25 Capability tests (see `CAPABILITIES.md`).
- 08:2x Protocol v1.0 written before any case text was opened. Only catalogue pages, tables of contents and search-result snippets had been seen (one snippet mentioned SJ 2.9: simultaneous yajnas at Akha and Piplana).
- 08:25–08:50 Download of the core texts (Bhaktachintamani, Vachanamrut, Harililamrut, Satsangijivan, Swamini Vato, several poems). Each file is in `fetch_log.csv` with its hash.
- 08:33 Reading started under `EXTRACTION_MANUAL.md`: BC in ten blocks, VA in four, SJ in seven, PP in two, SV in three. Four research strands ran beside it: outside records, repository census, comparison figures, medical and physical science.
- 08:42 BC reading complete (164 of 164 chapters). 08:54 VA complete (274 discourses). 09:04 SJ complete (328 chapters and 9 of the Mahatmya). 09:07 SV complete.
- 08:52 Akha/Piplana checked on the page image of the 1931 Vadtal edition of SJ canto 2: no simultaneity in the verse. Haridigvijay 27.52–62 has it explicitly.
- 08:58 Search of the Internet Archive in Gujarati script found the complete Haricharitramrut Sagar, the Harililakalpataru and about twenty early reminiscence books. Earlier note "not online" withdrawn (ERR04).
- 09:02 Decoder written for the old Gujarati fonts of these books (`code/sulekh.py`); character error rate 4.5% against 2,584 line pairs from another edition, most of it spelling differences.
- 09:08 Thirteen readers started on the early reminiscence books; then the Haricharitramrut Sagar.
- 09:15–13:10 Reading of the Haricharitramrut Sagar (12 volumes), the Harililakalpataru and the early books. The account's five-hour usage limit stopped about 30 readers part-way (ERR07); they were resumed. Cases D01 to D20 were written, each checked against the page text.
- 13:10–14:30 Remaining volumes and books finished: the Haricharitramrut Sagar up to 29.4, the Harililakalpataru, *Vicharan Lilamrut* 1 and 2, Nirgundas, Premanand's *Harikrishna-Narayan-Charitramrut*, Shukanand and others. The modern completion of the Haricharitramrut Sagar was moved out of the counts (ERR10).
- 14:10 Census finished: 57 repositories, 90 manuscript entries, 212 library records of 1800–1832.
- 14:30–15:28 Evidence database built. Duplicate tellings joined under a strict and a permissive rule, then compared with 120 pairs labelled by hand. Cases D21 to D24 added. Differences between versions coded (T2, T3) with a blind second reading.
- 15:28 Database pushed.
- 15:30–15:45 Second coding of 59 random reports. Claims table and paper written. While checking quotations, a misattributed saying was found (ERR17). While recomputing the growth figures, T3 was changed from "held" to "not settled" (ERR18).
- **Not done by this point:** the twelve reading blocks listed in the README, the works UN07 to UN11, continuous reading of the Sanskrit Satsangijivan, page-image checks of all priority chapters.
- 15:46–16:00 Muktanand's own books. His *Dharmakhyan* had been downloaded in part that morning and overlooked (ERR23, ERR24). Site map of vedic.study used to find the rest: 504 pages of his works, all fetched. *Dharmakhyan* read in full; *Satsang Shiromani*, *Vivek Chintamani* and *Panchratna* read in full by a smaller model; *Uddhavgita* and *Satigita* searched for the words listed below. The *Satsang Shiromani* (Samvat 1875) is now the oldest dated book in the corpus.
  - Search words (Gujarati): સમાધિ, નાડી, નાટક, પરચા, ઐશ્વર્ય, ચમત્કાર, સંશય, સંવત, સહજાનંદ, પાખંડ, શંકા, પ્રાણાયામ, પ્રાણવાયુ, અષ્ટાંગ, યોગકળા, દેહભાન, મૂર્છા, અક્ષરધામ, નજરે, રામાનંદ, સંતદાસ, લોજ, કાલવાણી, મેઘપુર, નીલકંઠ, વર્ણી, વૈદ. In the *Uddhavgita* and *Satigita* no hit concerns a trance, a test, a doubt of his own or a wonder of Swaminarayan.
  - The text layer of the archive.org volume of *Muktanand Kavya* is unusable; an earlier "searched" note was withdrawn (ERR25).

### 16:01-16:15 UTC

- Statements in the dossiers that a later version "adds" something were compared again with the Bhaktachintamani (D09, D10, D11, D13, D22). No new error.
- `08_validation/VALIDATION.md` written. `code/validate.py`: 48 checks, 0 failed.
- HCS 6.68.22-35 (he has "given up miracles"; live coals as the test of trance) added to the paper and the claims table after reading the passage in full.
- All 60 reports whose author was present or saw a trace, classes A2-A4, listed in `05_analysis/cumulative/first_person_reports.csv` and read again.
- Bhaktachintamani: printing of 1924 fetched from archive.org, read by machine (tesseract, Hindi model, 480 dpi) and compared with the web text. Same couplets, same order. The two sweet-water passages checked on the page images.
- A private reading page was made from the paper and the database (`code/build_page.py`). It is not shared.
- Haridigvijay: the scan has a Gujarati translation under the Sanskrit. New machine reading started, one pass for each script. The earlier entry "poor OCR" applied to the text layer of the archive, not to the scan.

### 16:16-16:30 UTC

- Satsangijivan 5.68 (the death) checked on the page images. The vanishing scene follows Bhagavata Purana 11.31, in verse 67 almost word for word. D18 changed.
- The same chapter says that the discourses were written down from memory and numbers them 262. Jetalpur 5, with the ball of light, is outside that number. D23 had overstated how secure its record is (ERR27).
- *Haridigvijay*, last chapter read on page images: by its own closing verses it was written at Gadhada beside Swaminarayan, by his order, and presented to him. The order "first the plain account, then the doubling" can no longer be claimed for Akha and Piplana (ERR28). This moves the case towards the affirmative side, though not past the conditions that fail.
- Vachanamrut printed at Bombay in 1877: Gadhada I-25 agrees with the modern text; the closing note names the four writers and counts 262 discourses, none from Jetalpur.
- PubMed searches "felt presence solitary exploration OR presence hallucination review" (1 result) and "bereavement hallucinations deceased prevalence sensory experiences" (2 results, one retracted) for section L of the science review.

### 16:31-17:00 UTC

- *Haridigvijay* (577 scanned pages) and the memoir of Bhayatmanand (322 pages) read in full from own machine readings; 130 reports added and compared with the older ones (111 judged pairs). Passages used in the cases were checked on page images (IMG18-IMG27).
- Verses of the *Haridigvijay* and the *Satsangijivan* compared by machine: whole verses are shared, so the two are not independent at Akha and Piplana, at Vadnagar and Visnagar, or on the teaching of breath and pulse (`05_analysis/hd_sj_parallels.md`, ERR31).
- The memoir compared with twelve other books. Achyutdas copied it at length and added the god Indra to the rain at Kalatalav (`05_analysis/copying`, new case D25). The *Kutch Lila* turned out to be another printing of his book (ERR32).
- D01, D02, D03, D04, D18, D19, D20, D21 and D23 extended from the two works. The judgement on no case changed. The sighting at Jetalpur (D23) is better supported than before; simultaneous presence (D04) is worse supported.
- Two place lookups at nominatim.openstreetmap.org (Vadnagar, Visnagar) for the distance of about 13 km.

### 17:00-17:10 UTC

- Outside check on a foretold death (D21, C10). The modern editors of the *Haricharitramrut Sagar* cite family registers and a memorial at Dharampur: queen Kushalkunvarba died on 10 March 1816 (EXT049, secondhand). The succession agrees with the Bombay Gazetteer, vol. VI (EXT048). Against the memoir's "fifteen days" the interval is about five weeks. The day given for her first meeting, "Posh vad 11, Monday" (HCS, LC), does not fit: that lunar day was a Thursday, 25 January 1816.
- Web search: "Dharampur state Gujarat Raja Vijayadev II mother regent Kushalkunvarba rani death ..." (dynasty lists name Kushal Kunverba as regent and disagree on dates; not used as evidence).
- *Dharampur, a brief sketch of its history and administration*: searched for the queen's name and for 1807-1831; she is not named.

### 17:00-17:15 UTC

- Vidhatranand's tracts (190 pages) and the volume on Achintyanand (159 pages) read in full by a smaller model.
- Vidhatranand writes that Gopalanand, Nityanand, Shukanand and others saw the heavenly cars and the flowers at the death (D18, E15). He took the scene from a known line of telling and gives no words of theirs. The judgement on D18 stays.
- Most of his third tract has the same text as the talks of Gopalanand, so its stories are counted once (`05_analysis/copying/README.md`).
- Found while entering the 2014 life of Achintyanand: rule A9 had not been applied to the modern prefaces of the other books (ERR33). 139 reports counted until now were taken out, and 26 from the two new books were never counted. Reports fell from 3,166 to 3,071 and episodes from 2,239 to 2,180 (strict rule), with the new books added. The eleven strongest reports and all judgements are unchanged.

### 17:15-17:30 UTC

- New case D26: Sachchidanand at Gadhada tells the visit to Dharampur (early 1816), with a note "with weekday and date" claimed in a book of 1880. Original passages read in seven works; BC 72 and LC ch. 25-27 read for the visit itself. What he is said to have told did happen. The time of telling is not given anywhere, and a messenger had been back.
- The two reports that claim a note made before the news are now in the acquisition list (G22) and in draft letter L2 (not sent).
- A fourth telling, with another doubter and another dish, was found in the unread talks of Aksharanand (986) by a search with both spellings of Dharampur.
- The first draft of D26 left out the talk of Nirgundas (433), which has the same occasion with a doubter. The table of duplicates showed it, and the case was rewritten before it entered the paper.
- Log rows added for searches and a download that had not been entered (meteor catalogue, two place lookups, the Dharampur web search).

### 17:18-17:40 UTC

- New case D27, the earthquake of 16 June 1819. Originals read side by side in BH, BY, PL, KL, HCS (two places), GP, RJ, NG, AV, LC, VC and GL; the papers of 1819-20 read through in the machine text and two pages on the image (EXT050-EXT052, EXTN26).
- A first draft explained the date in the *Haricharitramrut Sagar* (Ashadh sud 9 for Jeth vad 9) by the northern calendar. The author's own colophons (Thursday 10 May 1860; Saturday 5 September 1863) follow the Gujarat calendar, so the explanation was taken back before the case entered the paper.
- The 127 pages of the *Kutch Lila* that do not match the *Purushottam Lila* were read in full by a smaller model. Chapters 1-21 tell the same things in other words, so "another printing" (ERR32) is too narrow: it is another edition of the text. 11 reports count; 11 from the modern life of the author and the temple's appendices do not (rule A9).
- Appendix K of that book lists original letters at the Bhuj temple one by one. Fifteen were added to the census (M091-M105), with gap G23 and draft letter L8 (not sent). It also lists bones kept as relics (D18).

### 17:40-17:55 UTC

- New case D28 (six months under the fodder at Tera; the chest offered at Gondal) and D29 (Santdas's dives and journeys). Originals read side by side in PL, KL, BH, BY, BC, HS, HC, NG, VC, AV, HCS and DH.
- The copying note now covers a second source of Achyutdas, Bhumanand's year-book. The program first reported the aerial cars at Machhiyav as an addition. Reading both pages showed that Bhumanand has them. The line was corrected before it entered any file, and every row of the new table was read by eye.
- The name and years of the ruler of Gondal come from modern lists found by a web search. The Kathiawar Gazetteer has not been opened for this.

### 17:42-17:50 UTC

- The table of reports of something impossible told by an author who was there or saw a trace was checked against the cases. Seven had none. New: D30 (the giant jujube), D31 (Panchala, Sundariyana, Mangrol, Darya Khan's tomb, Gajakarna, the milk tree); D15 now has Kushalbai's rosary.
- The paper's row on the jujube was too short. Adbhutanand adds that he saw countless other wonders with his own eyes. That sentence is in the edition of 2013 and not in the older one; both have the sentence that he ate. The row now says so.
- The older edition of the talks was read for talks 23, 38 and 139 in its damaged machine text and agrees in substance with the edition of 2013.
- Sundariyana: that the flower gifts in the *Haricharitramrut Sagar* (from Spring) and in the *Lilachintamani* (from the merchants) are the same list was seen by reading both pages on the image (IMG36, IMG37).

### 17:50-18:00 UTC

- New case D32, people called back from the dead. All stories of this kind told in two or more books were read side by side, apart from D06-D08. For Bhaga Doshi and Bechar's wife the books nearest to the scene say that they were alive, and Swaminarayan says so himself.
- A first idea, that the wonder in Bhaga's story grew with time, was dropped: the version in which he is dead (HLK, 1855-58) is among the earliest on paper.
- A Madras report of 1824 gives a named patient without a pulse at the wrist for nearly 36 hours who came round (B15). Nine cholera books were searched for Kathiawar; none reports on its villages.
- Two lines about Vyapkanand in the talks of Adbhutanand were thought to be missing from the database. They are there, entered as a general statement (av_a, talk 21).

### 18:00-19:40 UTC

- New case D33, the famine of 1812-13. All passages on storing grain in the decoded books were read side by side with three outside accounts of the famine and of the comet of 1811 (EXT053-EXT055, page images IMG45-IMG48).
- The place of the comet in the sky of Gadhada was worked out from the JPL orbit (`code/comet1811.py`). A first try with the ready-made comet body of the PyEphem library gave places that disagree with the published ones and was thrown away.
- One converted date was a month late (ERR34). The other seven records with both a full Samvat date and a converted one were compared and stand.
- Muktanand's Uddhavgita and Satigita were read in full by a smaller model (245 stanzas and songs, work code MK). They hold no report of anything extraordinary and nothing about his change of mind.
- Readers are at work on the Purushottam Lila and on the talks of Aksharanand.

### 19:30-20:05 UTC

- New case D34, the death of the Nawab of Junagadh. Two outside records give the day, 26 February 1811 (EXT056, EXT057; both read on the page image). Two itineraries put Swaminarayan at Kariyana before and at Holi of that year.
- The first draft said that nobody who was in the room stands behind any version. That was wrong: by its editors' account Ramji's book goes back to Mulji Sheth, who is named as present. The draft was corrected before it was entered, and the point was then tested: the Haricharitramrut Sagar has Mulji Sheth in his service in just those weeks.
- Mulji Sheth's own book is said to survive in part. It was not found online (G24, W066).
- The readers have finished the Purushottam Lila (802 pages) and the talks of Aksharanand (1,034 pages). Their records are being checked and paired.

### 19:45-20:10 UTC

- The Purushottam Lila (802 pages) and the talks of Aksharanand (1,034 pages) are entered: 530 reports, 10 of them from modern lives and not counted. Five smaller-model readers compared every report with the earlier works (860 lines of judgement). The lead model read through all pairs judged the same and a random sample of the doubtful and the rejected ones, and changed five where one record covers two scenes. All places where a new report joined two episodes that had been separate were looked at one by one.
- New case D35, the helper on the road. It began with two stories in Aksharanand's talks about the monk Bhayatmanand, whose own memoir was then searched. A first draft said that the memoir is silent. That was not all: talk 57 of the memoir has a return from Udaipur in which Swaminarayan asks and is told (IMG65).
- A first count of the stories (25 in twelve books) was too high. The list under the table in D35 has 22 in ten books.

### 28 December 2026, about 20:05 UTC. Hidden finds (D36), a saying against raising the dead (D32)

- D36 written: seven finds of hidden money, deeds or goods in late collections; three versions of the 900 rupees put the pot on two sides of the tree; one deed story stands in two villages; a ring is added to the Burhanpur robbery of 1830. Six page images read (IMG73 to IMG78).
- D32 extended by Lalji of Shekhpat (HCS 10.26; page image IMG72). The man himself, as Nishkulanand, tells of the same visit without the accident (BC 54.34).
- `05_analysis/own_voice/README.md` says why the count of 5 in 62 is not used as evidence.
- Claims C66 to C68 added. The reading of the Harililamrut (332 vishram, seven blocks) is under way.

### 28 December 2026, 20:15-20:24 UTC. Harililamrut entered; a test of dates (D37)

- The Harililamrut (332 vishram, finished January 1889) is read in full and entered: 380 reports. Five smaller-model readers paired them with the earlier works; the lead model read all pairs judged the same and a sample of the doubtful ones, changed 13 and dropped 14 whose partner is not counted.
- Amendment A15 set out the test of dates before its results were read. Result: one clash of dates was made into a double presence, in 1889; seven others were left alone by their authors.
- A caution on the test: about 100 of its 106 agreements are the chronicle repeating talks under their own headings. They show that the method reads dates rightly. They are not independent agreement.
- Pages 519 and following of the last volume of the Haricharitramrut Sagar are a modern completion and are not used as evidence (ERR37).

### 28 December 2026, 20:26-20:41 UTC. Eclipses (D38)

- Eclipse stories were collected first and the sky computed afterwards, so the comparison is exploratory, not a blind test.
- The program agrees with NASA's catalogues within about 0.015 in magnitude for the eclipses compared.
- An earlier working note had the poem of 1830 running two winters together. Reading chapters 84 to 89 again showed the opposite: the poem is in order, and the eclipse supports it. The mistake had entered one row of D37 (ERR38).
- The date converter had a gap (ERR39). It gave no wrong dates, but left some months empty.
