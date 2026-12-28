# A memoir and its copy

**Finding.** Achyutdas of Bhuj copied long stretches of Bhayatmanand's memoir (BY) into his *Purushottam Lila* (PL). This gives a case in which the source, the copy and the changes can all be read.

## Is it a copy?

Runs of six consecutive words that the memoir (scan pages 44–303, 62,281 words) shares with other books. The control reverses the word order. Made with `code/shared_wording.py`.

| book | words | shared runs | control |
|---|---|---|---|
| Purushottam Lila (PL) | 188,026 | 3,496 | 0 |
| Kutch Lila, another printing of PL (KL; damaged text layer) | 203,553 | 1,815 | 0 |
| GP | 121,626 | 220 | 0 |
| BH | 105,850 | 101 | 0 |
| GL | 68,571 | 100 | 0 |
| VC part 1 | 158,346 | 73 | 0 |
| NG | 122,850 | 59 | 0 |
| VC part 2 | 201,132 | 52 | 0 |
| AV | 112,480 | 44 | 0 |
| RJ | 75,035 | 28 | 0 |
| MJ | 40,059 | 21 | 0 |
| HCS vol. 5 | 247,784 | 1 | 0 |
| HLK vol. 2 | 213,197 | 0 | 0 |

Direction: where the memoir says "I" and "me", PL says "Atmanand Swami". The memoirist was present and Achyutdas belongs to the next generation. The reverse would need a man to turn another's third-person story into his own memory throughout. Work codes are explained in `03_database/src/work_codes.csv`.

`code/copy_additions.py` follows the two texts side by side on scan pages 78–137 of the memoir, where most of the copying lies: 14,678 words, of which 7,630 stand in shared runs of five words or more; 24 places where the copy is longer by eight words or more, 30 where it is shorter. They are listed with their opening words in `memoir_vs_purushottam_lila.csv`. Most are chapter endings, headings and footnotes of the modern editors, or skipped sentences.

## What changed

| scene | memoir (scan page) | copy (scan page) | change |
|---|---|---|---|
| rain at Kalatalav | 96–97 | 295–296 | the cot-sized cloud dropped; **the god Indra comes in bodily form, bows and praises him** |
| sparrow stilled by his look | 78 | 314 | none in the text; a modern heading calls it a trance |
| Pragji's failed trance | 94 | 462–463 | none that matters |
| Ravji loses the power to entrance others | 98–99 | 702–703 | none; another wonder story follows in PL |
| blind scholar: "this is not a man" | 137 | 314 | none |

Both printings of Achyutdas's book have the sentence on Indra (PL scan p. 296, KL scan p. 203, both seen on the page image), and the chapter summary at the end of chapter 36 names it (PL p. 302). So it is not a modern editor's.

## A second source of the same author: Bhumanand's year-book (BH)

Achyutdas also follows Bhumanand's account by years. The two books share 2,416 runs of six consecutive words (control: 0). On the journey through Kutch before the rite of Dabhan the shared text runs on both sides of the added story. Found with `code/copy_additions.py`; every line of this table was then checked by reading both books, because the program can skip over a passage that both have (it reported Machhiyav as an addition; Bhumanand has it).

| scene | Bhumanand (scan page) | Achyutdas (scan page) | change |
|---|---|---|---|
| brackish water sweet in the Rann | 73 | 243–244 | thirst given to Lalji as well; "the streams of Ganga and Jamuna mix here" |
| after the crossing | 73: arrives at Vandhiya | 244 | **added:** the dead teacher Ramanand meets them in a divine body; two women fall into trance at sight of him; two children say "the one in front is God" |
| Tera, in Kutch | 100: "stayed there a few days and went back to Bhuj" | 418–420 | **added:** Santdas six months in trance under the fodder (D28) |
| women at Adhoi | 101 | 422–423 | **added:** they may not travel to Dabhan and are promised that they will see him at home in the clothes he wears there |
| riders from Adhoi | 101: five hundred | 422: five | smaller, perhaps a slip |
| a maund of sweets eaten at Halvad | 101 | 423 | none that matters |
| Ebhal Khachar's death: aerial cars in the sky | 158 | 507 | none |
| Dajibhai's death at Machhiyav: thousands see him come with aerial cars | 158 | 507 | none |
| Brahmanand kept alive | 176: the monks give him years of their own lives | 510 | shorter: "give him life, then he will stay" |

So this author added wonders at least four times to texts that he otherwise copied (Kalatalav, and the three in bold). He may have had other informants for them: he came from Dhufi, near Tera, and had met Santdas as a boy. He also passed on the wonders of his sources unchanged, and left one of them weaker. This table comes from the closely matching stretches only. A full count has to wait until the *Purushottam Lila* has been read from end to end.

## What it shows, and what it does not

- A wonder of the strongest kind can enter an honest eyewitness account in one act of copying.
- It is one of five wonder scenes in this stretch. That is no rate, and the other four argue for generally faithful copying.
- It says nothing on whether the rain itself was a wonder. That is dossier D25.
- In the memoir some words stand in round brackets. The editors use these for additions, so nothing here rests on them.

## The two printings of Achyutdas's book

The *Kutch Lila* (KL) has a damaged text layer, so its 619 pages were compared with PL by consonants only, ignoring spaces, in runs of 14 letters. 59% of its letters stand in runs shared with PL, and pages 53–555 match it nearly throughout. 127 pages, mostly the opening and pages 556–618, do not match and have to be read separately. Two unrelated books compared in the same way share 3% (Nirgundas) and 6% (Prasadanand, part 2). Made with `code/compare_printings.py`.

## Vidhatranand and Gopalanand's talks

Vidhatranand's tract *Purushottam Nirupan Varta* (VD pp. 141–167) has mostly the same text as the talks of Gopalanand (GV pp. 43–63): on 20 of these pages 51% to 93% of the letters stand in shared runs. Unrelated books share 4%. The stories in it (Mulji's naming test, the child who answers the merchant of Diu, the jamadar of Bhuj, Vyapkanand's many forms, Santdas and Daluji) are therefore one testimony under two names, and are counted once. Vidhatranand himself says that he writes what he heard from Gopalanand and others (p. 109). Which text came first is not known.
