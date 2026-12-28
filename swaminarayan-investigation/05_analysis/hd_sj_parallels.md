# The Haridigvijay and the Satsangijivan: shared verses

**Question.** Are Nityanand's *Haridigvijay* (HD) and Shatanand's *Satsangijivan* (SJ) two independent witnesses where they tell the same event?

**Answer.** No. They share whole verses. For the events below they count as one line of testimony.

## Measurement

`code/hd_sj_reuse.py` compares each half-verse of the SJ (33,086 of them, web text) with two machine readings of the 577 scanned pages of the HD (Tesseract, Hindi model at 400 dpi and Sanskrit model). Only consonants are compared. The control is the same half-verse with its words in reverse order.

| match score at least | SJ half-verses found in HD | control |
|---|---|---|
| 80 | 263 | 26 |
| 85 | 166 | 14 |
| 90 | 74 | 4 |
| 95 | 38 | 1 |

These are lower bounds: the print is hard to read by machine and 16 pages gave no Hindi reading or a partial one. Verse numbers in the list are counted from the web text. The list is `text_reuse/hd_sj_shared_half_verses.csv` (score 80 and above; at 80–84 about one entry in eight is chance).

Densest chapters: SJ 3.7, 2.47, 2.40, 3.58, 2.8, 2.9, 3.22.

## What the shared verses surround

| event | shared | only in HD | only in SJ |
|---|---|---|---|
| Akha and Piplana (HD 27.51–62; SJ 2.9.1–6) | the two hosts, the nine villagers, the heap of money | he enters both houses at once and leaves both at once | first Akha, "on that very day" Piplana |
| Vadnagar and Visnagar (HD 33.14–23; SJ 2.41.1–13; HD scan p. 426 read by eye) | the men's and women's names, the dishes, two and a half months of feeding | "he went to Vatapura and Vishapura at the same time" (33.14) | people of both towns come out together to meet him |
| Teaching of breath and pulse (HD 27.34–50; SJ 2.8) | the drawing-in, the gaze, the practice | | |

On HD 33.14 the modern Gujarati translation printed below the verse says that he went first to Vadnagar and then to Visnagar. The editors' footnote says that he went to both at once, as at Akha and Piplana. The Sanskrit word is *yugapad*, "at the same time".

## Which came first?

Not proved. For the SJ, or its draft, being older: SJ chapters are reported by a later work (HCS 12.2) as made in Swaminarayan's presence, while Nityanand is said there to be about to write; HD 39.7 and 35.26–30 already speak of Shatanand's planned book, and the SJ never speaks of the HD. For the HD being older or equal: its closing verses say that it was composed beside him at his order. Its account reaches the governor's meeting at Rajkot of February 1830, so it was finished after that.

## Consequence

One of the two authors had the other's text, or both had a common draft. Where the texts part, one of them changed it. At both pairs of towns the point of parting is the doubling itself. The evidence for simultaneous presence is therefore one author's addition to, or the other's removal from, a shared text, and not the agreement of two monks.
