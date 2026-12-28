# The reported supernatural acts of Swaminarayan (1781–1830): an investigation

**Answer in short.** The evidence that could be read does not establish that Swaminarayan performed an act beyond the known limits of physics or biology. It does not rule it out either.

- **What is well supported:** people around him fell into deep trances, some of them in public. A Bombay newspaper reported the claim in 1822, in his lifetime.
- **What remains unexplained as described:** salt water that a named man found sweet, a light seen by an assembly on 14 April 1826, trances in which no pulse was felt, and deaths on announced days. In each, the observation that would decide the matter is missing.
- **What was not found:** an outsider who saw a wonder, a prediction on paper from before its outcome, or two accounts of one wonder that are shown to be independent.
- **What could change this:** 16 bodies of material that are unread or only partly examined, and archives that cannot be reached online.

The work was done by one AI system on 28 December 2026. It is not peer reviewed, not independently replicated and not preregistered.

## Where things are

| | Deliverable | Place |
|---|---|---|
| A | Concise answer | this page |
| B | Paper | [`06_paper/PAPER.md`](06_paper/PAPER.md), also `.html` and `.docx`; one-page [`BRIEF.md`](06_paper/BRIEF.md) |
| C | Database | `03_database/evidence.sqlite`, `evidence.xlsx`, `evidence.json.gz`, and one CSV per table in `03_database/csv/` |
| D | Census of repositories and manuscripts | [`02_census/`](02_census/), with `unread_material.csv` for what is not covered |
| – | Everything so far in one text file, for a second reader | [`06_paper/ALL_FINDINGS.md`](06_paper/ALL_FINDINGS.md) |
| E | 35 case dossiers | [`04_dossiers/README.md`](04_dossiers/README.md) |
| F | Search log | [`01_log/`](01_log/): `SEARCH_LOG.csv` (all queries), `research_log.md`, `access_failures.csv`, `error_log.csv` |
| G | Code and checks | `code/`, [`08_validation/VALIDATION.md`](08_validation/VALIDATION.md) |
| H | What to ask for next, and draft letters | [`07_acquisition/`](07_acquisition/). No letter has been sent |
| I | Claim-by-claim table | [`06_paper/CLAIM_TABLE.md`](06_paper/CLAIM_TABLE.md) |

The rules were written first: [`00_protocol/PROTOCOL.md`](00_protocol/PROTOCOL.md), with dated amendments.

## Searching the database

```
python3 - <<'PY'
import sqlite3
c = sqlite3.connect('03_database/evidence.sqlite')
for r in c.execute("select * from search where search match 'seawater OR salt' limit 5"): print(r)
PY
```

`AT.` is one report in one book, `EV.` one episode under the strict rule, `EP.` under the permissive rule, `D01` to `D35` are cases. Report and case numbers do not change. An episode takes the number of its earliest telling, so its number can change when an older book is added; every such change is listed in `03_database/src/event_id_changes.csv`.

## How to resume

1. Read `02_census/unread_material.csv`. UN19 (two manuscripts in Ahmedabad) and UN20 (letters and drafts) have the best chance of changing something.
2. Downloaded and still to read at the time of this version: Harililamrut, Brahmanand's works, Tadrupanand, Durgpur Mahatmya, Uttar Gujaratni Lila, Bhakt Akhyan and its companions, the songs of Muktanand. The links are in `03_database/src/editions.csv`.
3. Fetch a book with `code/fetch.sh`, turn it into text with `code/sulekh.py` or `code/ocr_pdf.sh`, cut it with `code/chunk_book.py`.
4. Read it under `00_protocol/EXTRACTION_MANUAL.md`. Save records in `03_database/extract/`. Test them with `code/check_extract.py`, which compares every quotation with the text.
5. Compare new reports with existing episodes (`code/dedupe/README.md`) and add the verdicts to `05_analysis/dedupe/pair_judgements.csv`.
6. Rebuild: `python3 code/build_db.py`, `code/cumulative.py`, `code/growth.py`, `code/build_dossiers.py`, `code/claims.py`, `code/build_paper.py`.

Full source texts are not stored here, because many are under copyright. Links and checksums are in `01_log/fetch_log.csv`.
