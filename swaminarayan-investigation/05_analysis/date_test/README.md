# Test of dates

**Question.** Do the books ever put him in two places on one day, and does anybody call that a wonder? The rule was written down first (protocol amendment A15).

**Method.** `code/date_test.py` finds every sentence in the decoded books that gives a month, a half of the month and a lunar day. It compares them with the 273 dated headings of the Vachanamrut. Dated lists and itineraries that the pattern cannot read, above all chapter 8 of the Hari Vicharan, were compared by eye.

| Step | Count |
|---|---|
| Dated sentences found | 847 |
| On the lunar day of a heading, any year | 574 |
| Also in its year (`same_day.csv`) | 127 |
| Same place named nearby | 106 |
| Read one by one (`by_eye.csv`) | 21: 2 clashes, 1 dissolved, 8 agree, 3 stand in modern text, 7 belong to another year |

**What the agreement is worth.** 102 of the 106 stand in the Haricharitramrut Sagar, which mostly retells these very talks under their own headings. They show that the method reads dates rightly. They are not independent evidence that he was there.

**Result.** `clashes.csv` lists eleven: nine that remain and two that dissolved. X1 and X3 are told as a double presence, both only in the Harililamrut, finished in 1889. In X4 and X7 the same poet of 1830 contradicts himself. X11 was found later, through the eclipses (D38).

**Limits.** The year is often not in the sentence; the script then takes the last year named before it, which can be wrong. A sentence that says "the next day" is missed. The text of the books is not in this repository for copyright reasons; the editions are in `03_database/src/editions.csv`. Dates were converted with `code/samvat.py`.
