# Validation report

28 December 2026. All checks were made by the AI system that did the research, or by helper instances of the same family. **This is internal checking. It is not peer review and not independent replication.** Independent readers of Gujarati and Sanskrit would be the most useful next step.

## 1. Checks that anyone can repeat with the files here

`python3 code/validate.py` tests the finished database, the paper and the dossiers: table integrity, links between tables, sums, numbers in the paper against the database, numbers of cases and outside records, and files named in the documents. Results: `automatic_checks.csv`.

## 2. Was everything listed as read really read?

`read_audit.csv`. The text of each file was sampled every 500 characters, and each sample of 40 characters was looked for in what had been displayed to the readers.

- Every work listed in the paper as read is at 98% or more, with three explained exceptions. *Swamini Vato* (78%): samples that cross from Gujarati to English cannot match; a line-by-line check found all 4,481 Gujarati and all 6,000 English lines. *Vachanamrut* in English (90%): the unmatched sample is a heading written by the program. *Adbhutanand* (96%): pages 1–121 were read in an older edition.
- The Sanskrit of the Satsangijivan (18%) and the Gujarati of the Vachanamrut (29%) were opened at the recorded passages only.
- Haricharitramrut Sagar, volume 12: the text from 29.5 on (pp. 520 ff.) is a modern completion and is not counted.
- **What this proves:** the text was put before a reader. It does not prove attention or understanding.

In a few blocks the number of coverage entries differs from the number of files, because a reader wrote one entry for two files or two for one. The pages covered agree. The largest differences are in *Gadhpur Lila* (second block: 142 entries for 111 units), HCS volume 5 (first block: 19 for 23) and *Vicharan Lilamrut* (70 for 65; 33 for 26).

## 3. Quotations

`code/check_extract.py` compared every quotation with the text it is cited from. The final run found no quotation missing. Quotations in the dossiers were checked again by `code/build_dossiers.py --check`; those read by eye from page images are marked so. A quotation that is present can still be misread.

## 4. Meaning: page images

`image_checks.csv`. Passages on which a case depends were compared with page images of printed editions, among them Satsangijivan 2.9 and 2.44, Haridigvijay 27, the newspaper of 1822 and Premanand's lesson on pulse and breath. One check exposed an error in two dossiers (ERR26). A later round (IMG11–IMG17) covered Vachanamrut Gadhada I-25 and the closing note in the edition of 1877, the death chapter of the Satsangijivan, the funeral verses of the Bhaktachintamani and the closing verses of the Haridigvijay; it exposed two more errors of mine (ERR27, ERR28). Page images of these priority passages were **not** checked: Bhaktachintamani 133–155 and 160 except 134.9–21; for the Bhaktachintamani the machine comparison with the 1924 printing stands in.

**The Bhaktachintamani against a printing of 1924.** The whole web text (8,527 couplets) was compared by machine with an older printing in Devanagari type (`bc_1924_comparison.csv`, `code/compare_bc1924.py`). 8,413 couplets were found, in the same order; 23 of these stand on two pages that the scan has out of order. For the other 114 the machine reading failed, but the couplets on both sides follow in place. No couplet was found in the print that the web text lacks. The comparison uses consonants only, so a changed word could escape it. Both texts are printed ones: the comparison says nothing about manuscripts.

## 5. Coding

- **Second reading of a random sample** (`second_coding_60.csv`, seed 18300601). Same kind of claim in 52 of 59 (kappa 0.84). Public or physical claim or not: 55 of 59 (0.86). How the author knew: 46 of 59 (0.42, fair to moderate). Author present or saw a trace: 59 of 59.
- **Joining of repeated tellings.** Against 120 pairs labelled by hand: joined pairs were right in 98%, and 93% of true pairs were joined. The pairs for hand labelling were drawn from likely pairs, so the second figure says nothing about pairs that the scoring program never proposed.
- **Differences between versions.** Blind second reading of 26 episodes: contradiction kappa 0.75; direction kappa 0.37. For this reason test T3 is reported as not settled.

## 6. Dates

`calendar_audit_bc.csv` recomputes the dates of the Bhaktachintamani that name a weekday, under three reckonings of the year. The computing (`code/samvat.py`) uses modern astronomy; local almanacs could differ by a day. The colophons of Muktanand's books do not agree on one reckoning, so two of them keep two possible years.

## 7. Errors

`01_log/error_log.csv` lists every error found, with its effect. The gravest were: a work wrongly listed as not online (ERR23); a search of an unusable text layer counted as a search (ERR25); a saying credited to the wrong speaker (ERR17); a claim that a story had grown where the earlier text already had the detail (ERR26); and a growth test read too favourably (ERR18).

After ERR26 every other statement in the dossiers that a later version adds something was listed, and those that rest on the Bhaktachintamani (D09, D10, D11, D13, D22) were compared with its verses again. No further error of this kind was found.

## 8. What has not been validated

- No scholar of Gujarati, Braj or Sanskrit has checked a translation.
- No manuscript was compared.
- Medical and physical sources marked "abstract" or "secondhand" in `05_analysis/science_sources.csv` were not read in full.
- Three outside records rest on machine-read text for an author or page (EXT044, EXT045, EXT046).
