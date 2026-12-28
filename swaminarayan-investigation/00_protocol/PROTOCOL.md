# Research protocol

**Project:** Historical investigation of the reported extraordinary acts of Sahajanand Swami (Swaminarayan), 1781–1830
**Version 1.0 — written 2026-12-28 (UTC), before any case was read or adjudicated.**
**Registration status:** NOT registered anywhere. The only date evidence is this repository's git history. It must not be called "preregistered".
**Investigator:** one AI system (Claude) working with helper instances of the same system. No human expert took part. Any "second pass" is therefore an *internal check*, not independent review.

## 1. The question

Did Swaminarayan perform at least one act that would require a substantial revision of what is understood to be physically or biologically possible?

Two other questions are explicitly *not* substituted for it: whether he existed, and whether he was God. Neither a "yes" nor a "no" here answers the theological question.

## 2. What was already known or believed before reading (so exploratory work can be told from prospective tests)

From general background knowledge, not yet verified in this project:

1. He is a securely historical person with contemporary outside notice (Reginald Heber met him in March 1825; John Malcolm met him in February 1830; notices in the *Asiatic Journal* in the 1820s).
2. The Vachanamrut is a set of dated discourses recorded by senior disciples during his life.
3. Nishkulanand's *Bhaktachintamani* (BC) and Shatanand's *Satsangijivan* (SJ) are contemporary or near-contemporary disciple works. *Harililamrut* is later (second half of the 19th century).
4. Samadhi (trance) reports are a widely known feature of his early ministry.
5. The commissioning brief itself supplied a list of high-priority cases with chapter numbers. Those chapter numbers are *prior information*, not discoveries of this project, and are to be checked rather than assumed.
6. General familiarity with the comparators (Ramakrishna, Shirdi Sai Baba, Sathya Sai Baba, Joseph Smith, Bahá'u'lláh) and with the literature on miracle testimony.

**Investigator's stated prior expectation (a bias to be guarded against):** that the corpus would show sincere, partly eyewitness testimony, but would probably not contain observations specific enough to demonstrate a violation of physical law. The overturn search (section 11) exists because of this expectation.

### Prospective tests
These predictions were written before reading. Results will be reported whether or not they come true.

| ID | Prediction | How it is tested |
|---|---|---|
| T1 | In BC, more than half of the distinct extraordinary episodes are private experiences (vision, dream, trance content, divine escort at death) rather than publicly observable physical anomalies. | Anomaly class coding over all BC chapters read. |
| T2 | Episodes attested in more than one early work will disagree on at least one material detail (place, date, participants, order, number) in more than half the cases. | Pairwise collation of the multiply attested set. |
| T3 | Where an episode has datable versions, the later version will more often contain the *stronger* anomaly than the weaker one. | Direction-of-change coding of the collated set. |
| T4 | No non-devotee contemporary record accessible here will confirm the *extraordinary component* of any episode as an observation of its author. | External record table. |
| T5 | At least one outside contemporary record will show that a reputation for extraordinary acts already existed in his lifetime. | External record table. |
| T6 | Fewer than 10% of episodes will have a named participant who left a separately preserved first-person account. | Witness table. |
| T7 | No episode of prediction will have a surviving record demonstrably written before the outcome. | Event table. |

## 3. Research questions
Q1 corpus; Q2 distinct episodes and agents; Q3 earliest attestation; Q4 witnesses and independent routes; Q5 external records; Q6 ordinary explanations; Q7 cumulative weight; Q8 specific violated principle; Q9 comparators. (Full wording as in the commissioning brief; each is answered separately in the paper.)

## 4. Units of analysis

* **Work** – an intellectual composition (e.g. BC). Editions, scans, translations and chapters are *not* separate works.
* **Passage** – a locatable stretch of a work.
* **Attestation** – one work's report of one episode.
* **Episode (event)** – a report tied to a particular person/group and occasion. Generic statements ("he sent thousands into samadhi") are coded as *generic claims*, not as episodes.
* **Claim** – one asserted anomaly inside an episode.
* **Candidate event** – an episode that asserts something externally observable (class A2–A4 below).

### Inclusion
Any passage reporting, about the period 1781–1830 or attributed to Swaminarayan's agency afterwards, an occurrence presented as exceeding ordinary human capacity or ordinary nature; including those done by disciples, and including experiences attributed to his influence.

### Exclusion (each exclusion is logged with its reason)
E1 mythological/puranic narrative not about him or his disciples; E2 purely theological claims of status or power without an occurrence; E3 metaphor or devotional hyperbole; E4 ordinary events only praised as "divine"; E5 post-1830 phenomena not attributed to him; E6 passage illegible; E7 duplicates (linked, not deleted).

## 5. Coding scales

**Anomaly class** (what the text *asserts*, not what is accepted)
* A0 none · A1 private experience (vision, dream, trance content, deathbed vision) · A2 information claim (prediction, knowledge of thoughts or distant events) · A3 public outcome lying inside the range of known natural variation as described (recovery, rain, rescue, apparent breathlessness) · A4 public outcome which, *if accurately described*, conflicts with well-supported physical or biological principles (one body in two places, matter from nothing, revival after established death).

**Proximity of attestation**
* P1 author personally took part · P2 author saw the aftermath/object · P3 author names an informant who took part · P4 narrator attributes speech to a participant without saying how he knows it · P5 crowd report without individual accounts · P6 repetition of an earlier work · P7 relationship unknown.

**Date distance** D1 ≤1 yr; D2 1–10; D3 10–30; D4 30–70; D5 >70; D? undated.

**Independence.** Two attestations are *demonstrated independent* only if there is positive evidence that neither used the other nor a common written source, and that each rests on a different participant or observer. Shared membership of the fellowship is *not* evidence of copying. Lack of evidence of copying is *not* proof of independence. States: Independent / Dependent / Partly dependent / Unknown. Unknown is the default.

**Witness attributes:** named?; own account?; insider at the time?; sceptical at the time?; relevant expertise?; opportunity to observe the decisive fact?

## 6. Duplicate rules
* **Strict rule (gives the lower bound):** two reports are the same episode if they share the main participant(s) *or* place, plus the same core sequence, even if dates or secondary details differ.
* **Permissive rule (gives the upper bound):** two reports are the same episode only if participant, place and core sequence all agree.
* Uncertain matches are kept as separate records joined by a "possible duplicate" link.

## 7. Evidentiary thresholds

**Ordinary fact** ("a gathering occurred", "X recovered"): one well-placed near-contemporary source without contradiction → *probable*; two independent sources, or one plus external record → *established*.

**Anomalous observation.** Six gates. All must be met before a violation is called *demonstrated*:
1. **Occurrence** – the underlying occasion is at least *probable*.
2. **Critical observation** – the specific observation that separates anomaly from ordinary explanation was made and is recorded (e.g. both places timed by a common clock; container inspected before; death established by criteria that could not be mistaken).
3. **Observer** – recorded by, or traceable to, a named person placed and able to make that observation.
4. **Timing/provenance** – recorded close enough to the event (or before the outcome, for predictions) in a source whose date and text are secure.
5. **Alternatives** – every ordinary explanation with positive support or reasonable prior plausibility predicts something the record contradicts.
6. **Principle** – a specific principle can be named and stated.

A case that fails a gate because the record is silent is *undetermined*, not *refuted*.

**Status labels:** established fact · probable event · uncertain report · unexplained observation · contradicted · demonstrated violation.

## 8. What would change the judgment

*Towards an anomaly:* a dated, pre-outcome written prediction; a non-devotee's or sceptic's own contemporaneous record of the decisive observation; two demonstrably independent, timed accounts for the double-presence cases; physician notes meeting irreversible-death criteria followed by survival; a physical object whose composition or custody has no ordinary route; or a statistical excess against a known denominator.

*Away from an anomaly:* dated evidence that contradicts the occasion; an earlier version lacking the anomaly; a shared source behind apparently separate accounts; evidence of an ordinary route; a participant's own account denying or omitting it; records of failure and their explanation.

Both searches are to be carried out deliberately and logged, including negative results.

## 9. Coverage vocabulary
* **READ** – every line of the chapter was read continuously in the stated language and edition by an instance of this AI.
* **READ-OCR** – as above, on uncorrected OCR text; characters uncertain.
* **IMG** – the page image itself was inspected.
* **KW** – keyword search only.
* **CAT** – catalogue description only.
* **NONE** – not examined.
A chapter is counted in one category only: the highest actually reached. No extrapolation.

## 10. Procedures
1. Discover works; record access level and hash of every file used.
2. Read core works continuously, chapter by chapter; log every chapter including zero-finding ones.
3. Extract episodes to the database with a short original quotation and locator.
4. Machine-verify that every quotation is really present in the stored source text; failures go to the error log.
5. Collate priority cases across works; inspect page images where the reading matters.
6. Search external records jurisdiction by jurisdiction; type every negative (inaccessible / missing series / unindexed / searched and absent / informative absence).
7. Dependency graph, affirmative and sceptical case, and alternative-explanation table for each major case.
8. Cumulative analysis with bounds, correlation and sensitivity.
9. Comparators selected by a rule stated *before* they are examined (see 12).
10. Audit, second pass, overturn search.

## 11. Overturn search
After a provisional conclusion is reached, search specifically for the evidence listed in section 8 that would reverse it, in the accessible corpus and catalogues.

## 12. Comparator rule (fixed now)
The five named in the brief (Ramakrishna, Shirdi Sai Baba, Sathya Sai Baba, Joseph Smith, Bahá'u'lláh), plus figures meeting **all** of: (a) lived after 1600; (b) contemporaneous documents from named eyewitnesses survive; (c) at least one *physical* anomaly reported by a source outside or hostile to the movement, or examined by a formal inquiry. Expected additions to be tested against the rule: Joseph of Cupertino, D. D. Home, Padre Pio, the convulsionnaires of Saint-Médard. This is a purposive sample; it cannot support a worldwide ranking.

## 13. Stopping rules
* Per work: stop when every accessible chapter has been read, or access fails and the failure is logged.
* Per external archive: stop when the public interface has been queried with at least the core name variants and place names, or when access requires credentials, payment, visit or correspondence.
* Per case: stop when a further accessible search has returned nothing new twice in a row.
* Overall: stop when all accessible core works are read *or* resources run out. Whichever applies is reported, with a restart record.

## 14. Ethics and handling
Quotations from copyrighted editions are kept short. Full source texts are not redistributed; URLs, hashes and the fetch script are supplied instead. No archive, temple or person is contacted; draft requests are supplied unsent. Religious belief is treated with respect; "unexplained", "undetermined" and "false" are kept distinct.

---
## Amendments
**A1 (2026-12-28, about 09:10 UTC). Corpus enlarged.** The protocol was written believing that the *Haricharitramrut Sagar*, the *Harililakalpataru* and most early reminiscence books were not online. A later search in Gujarati script found them. They are added as new works. The rules for coding, independence and thresholds are unchanged. By the time of this amendment the Bhaktachintamani, Satsangijivan, Vachanamrut, Purushottam Prakash and Swamini Vato had already been read and coded, so reading of the new works is **not blind** to those results.

**A2 (same time). New work codes.** HCS (Haricharitramrut Sagar), HLK (Harililakalpataru), RJ (Ramji Sheth), LC (Lakshmiram, Lila-chintamani), GL (Maharajni Lila, ascribed to Gopalanand), GV (Gopalanand Vato), BH (Bhumanand, prose Harililamrut), HC (Haricharitrachintamani, Vasudevcharandas), GP (Paramchaitanyanand, Gadhpur Lila), HK (Harikrishna-Narayan-Charitramrut, Premanand), and others listed in `02_census/works.csv`.

**A3 (same time). Unit of reading for the new works.** They are read in chunks of about 28,000 characters with PDF page numbers kept. The coverage record is one line per chunk, not per chapter. In very long works repeated generic lines are counted once per chunk.

**A4 (same time). Readers.** Most works were read by copies of the main model. The *Haricharitramrut Sagar* is mostly read by a smaller model of the same family; the block table says which. Both follow the same manual, and all quotations are checked by machine.

**A5 (same time). Outcome of test T1.** T1 (more than half of BC episodes are private experiences) **failed**: 52 of 278 raw BC episode records (19%) are class A1. This is recorded here before the other tests are evaluated.

**A6 (2026-12-28, about 14:00–15:30 UTC). Added analyses.** None of these stood in version 1.0. They are exploratory: text-reuse comparison between books (`05_analysis/text_reuse`); keyword search for the priority cases in every text set (`05_analysis/case_search`); searches for pulse examinations and for coals laid on people in trance, which led to cases D19 and D20; pattern search for announced deaths (D21); computed eclipses for 1826–1852; a check of a printed catalogue of meteors for D23.

**A7 (same time). Duplicate detection with model help.** Likely pairs were scored by a program on names, places and wording, then grouped by a smaller model in seven batches; 542 pairs across groups were checked separately; six of those judgments were overruled by the coordinator. Section 5's rules did not change. The result was compared with 120 pairs labelled by hand (`08_validation/dedupe_hand_labels.csv`).

**A8 (same time). Coding of differences between versions (T2, T3).** A smaller model coded the 152 episodes told by three or more works. A blind second reading covered 26, drawn with a recorded seed.

**A9 (same time). Exclusion.** Prefaces, modern insertions shown in brackets, and the modern completion of the Haricharitramrut Sagar (29.5 on) are left out of all counts. Records from the completion are kept in `03_database/extract_excluded/`.

**A10 (2026-12-28, about 15:50 UTC). Outcomes.** T1 failed (see A5). T2 held: 104 of 147 judged. T3 is **not settled**: the reader's coding gives 63 stronger to 13 weaker, but agreement on direction was only fair, and comparing one early with several late versions favours "stronger". A like-for-like check on the coarse scale gives 52 up, 62 down, 228 unchanged (`code/growth.py`). This check was devised after the first result was seen. T4 to T7 held within the material reached.

**A11 (same time). Second coding.** Fifty-nine of sixty randomly drawn reports were recoded from the original wording without sight of the first codes (seed 18300601; one was dropped because its passage could not be located by machine). See `code/recode_agreement.py`.

**A12 (2026-12-28, about 16:00 UTC). Three works by Muktanand added.** DH (Dharmakhyan, 165 stanzas and songs, read by the lead model), SS (Satsang Shiromani, 24 chapters) and MV (Vivek Chintamani and Panchratna, 70 parts), the last two read by a smaller model. Earlier amendments and the unread list had said that the Dharmakhyan was not online; it was (ERR23). It was read after the conclusions had been drafted, so this reading is **not blind**. Where an older work now holds the earliest telling, the episode number follows it (`03_database/src/event_id_changes.csv`). The figures in A10 are those of the state before this addition; current ones are in the paper.

**A13 (2026-12-28, 16:30–17:10 UTC). Four more works.** HD (Haridigvijay) and BY (Bhayatmanand's memoir), from own machine readings of page scans; VD (Vidhatranand's tracts) and AN (Achintyanand's hymns and songs). Read by a smaller model after the conclusions had been drafted, so **not blind**. Case D25 was chosen because of what this reading found.

**A14 (2026-12-28, about 17:10 UTC). Rule A9 applied throughout.** A9 leaves modern prefaces and insertions out of all counts. Until now this had been done only for the completion of the Haricharitramrut Sagar (ERR33). `03_database/src/excluded_reports.csv` now lists every report that stands only in a modern preface, a modern life of an author, a footnote, an appendix or an insertion marked by the reader, and the build leaves these out. The appendix of Nirgundas's talks (NG pp. 509–525) stays in, because its origin is not clear. Where a modern editor retells something that the old text also tells, the old text's report stays.

**A15 (2026-12-28, 20:15 UTC). A test of "two places on one day", its rule written down before the search.** While the Harililamrut was being read, one passage (8.35.15–22) pointed to a dated discourse in the Vachanamrut as proof that he sat at Gadhada on the day on which he left Surat (Magshar sud 2, Samvat 1881). That one conflict was therefore known before this rule was written; no other was. The rule:

1. *Fixed points.* The date and place in the heading of each of the discourses of the Vachanamrut that have both.
2. *Compared with.* Every sentence in the other works read that puts Swaminarayan in a named place on a named month, half and lunar day, and whose year is stated or follows from the chapter.
3. *Conflict.* The same lunar day in the same year (or the day before or after, if the distance could not be ridden) at places more than 60 km apart.
4. *Before a conflict counts for anything,* four ordinary sources of error are looked at: a slip in one numeral or half-month, a different way of counting the year, a chronicle that arranges undated scenes under a festival, and copying from one book into another.
5. *What would count for simultaneous presence.* Two records of the same day, written independently and near the time, each by or from somebody present, with places too far apart, and no sign of an error in either. A single slip among some 260 dated headings and hundreds of dated sentences is expected without any wonder, so the number of conflicts is to be reported together with the number of agreements.
