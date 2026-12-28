# Capabilities and access actually available (stated before results)

Dated 2026-12-28 (UTC). "Access" words mean exactly what is written here and nothing more.

| Level | Meaning in this project | What was reached |
|---|---|---|
| Physical access | handling a manuscript or object | **None.** |
| Authenticated manuscript images | colour or grey images of a handwritten folio, with a shelf mark confirmed by the holding institution | **One item:** Bodleian MS. Ind. Inst. Sansk. 72 (Shikshapatri), 13 of 384 images seen. It tells no wonder. For the books that do, none was open. |
| Page images of printed editions | scans of printed books | Yes, for selected pages (Internet Archive scans). Each one inspected is listed in `08_validation/image_checks.csv`. |
| Searchable text, clean | typed or born-digital text | Yes: Bhaktachintamani, Satsangijivan (Sanskrit, Gujarati, English), Vachanamrut (Gujarati, English), Harililamrut, Swamini Vato, some Nishkulanand and Muktanand poems. |
| Searchable text, machine-read | OCR, characters uncertain | Yes: Haridigvijay (one passage read, the rest by keyword), an older edition of Adbhutanand Swami's talks, Mashruwala 1940, Satsangijivan Gujarati prose translation, colonial books. |
| Text decoded from old Gujarati fonts | the PDF text layer uses a private font and was decoded by `code/sulekh.py` (character error about 4.5%, mostly spelling) | Yes: Haricharitramrut Sagar, Harililakalpataru (Gujarati part) and about twenty early books. |
| Public catalogue | descriptions, not contents | Partly. See `02_census/`. |
| Secondhand catalogue | a scholar's printed summary of an unpublished catalogue | Yes: Y. Trivedi's dissertation, Appendix A. |

**Search tools.** One general web search tool; Consensus and PubMed for scientific papers; direct HTTP download from public sites; Internet Archive metadata and full text. No subscription databases (no JSTOR, ProQuest, Brill, Adam Matthew, British Library digital collections by login), no archive reading rooms, no paid genealogy or newspaper services.

**Languages.** Texts were read by an AI system in Gujarati, Sanskrit, Braj/Hindi, Marathi and English. No human philologist checked any reading. Persian and Modi-script Marathi records were not read.

**Image reading.** Tesseract OCR (Gujarati, Devanagari, English) and direct visual inspection of page images by the AI.

**Computing.** Four processors, about 15 GB memory, a temporary machine that is erased after the session. Everything needed to repeat the work is in this repository, except full source texts, which are given as URLs and SHA-256 hashes for copyright reasons.

**People.** No human expert took part. Reading was split among several copies of the same AI system that followed one manual. Their second looks are *internal checks*, not independent review.

**Not done.** No archive, temple, scholar or family was contacted. No request was sent.

**Sites that could not be used** (refused or unreachable): see `01_log/access_failures.csv`.
