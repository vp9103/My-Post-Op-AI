# Search manual (external records, census, comparators, science)

* Log **every** query and page access as one CSV row in your own log file under `01_log/parts/`: `utc,tool,query_or_url,language,location,result,status,note`. `status` ∈ {found, no_result, blocked, error, login_required, paywalled, catalogue_only, read_full, read_part}. Use Python csv so quoting is valid.
* For every negative result choose one: `inaccessible_archive`, `missing_series`, `unindexed_series`, `searched_absent`, `informative_absence`.
* Quote only text you actually have on screen. Save the source text you rely on to the raw folder you are given (public-domain full text is fine there; that folder is not published). Give work, edition, volume, page, URL.
* Distinguish: read by you / search snippet only / cited second-hand from X.
* Never invent a shelf mark, page, date, quotation or holding. If not found, say not found.
* Use plain `curl` with its default user agent. If a site returns a bot challenge, log `blocked` and move on; do not try to evade it. Do not log in, do not create accounts, do not contact anyone, do not submit forms that send a request to an institution.
* Do not put any personal data of the user in requests.
* archive.org: advancedsearch.php JSON for discovery; `https://archive.org/download/<id>/<file>_djvu.txt` for text. Wikisource, Google Books search API (`https://www.googleapis.com/books/v1/volumes?q=`), HathiTrust full-text search (may be blocked), Gutenberg are options.
* Statements about what a document confirms must be exact: relationship, transaction, attendance, reputation, or the extraordinary component itself.
