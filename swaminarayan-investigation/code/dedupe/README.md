# How repeated tellings were joined

1. `pairs.py` scores every pair of reports on shared people, place, kind of event and wording.
2. `fit.py` and `batch.py` cut the likely pairs into groups small enough to read.
3. A smaller model read each group under `RULES_groups.txt` and marked pairs P (same under both rules), S (same under the strict rule only) or N (different).
4. `cross.py` finds likely pairs that fell into different groups. A model judged 542 of them under `RULES_cross.txt`. Six verdicts were overruled by the coordinator.
5. `merge.py` and `judge.py` write `05_analysis/dedupe/pair_judgements.csv`, which `code/build_db.py` reads.
6. `validate.py` compares the outcome with 120 pairs labelled by hand.

Steps 1 to 5 write working files that are not kept here. The judgments themselves are kept, so the database can be rebuilt without them.

**Limits.** Two tellings with different names, places and wording may still be one episode and stay apart. The count of episodes is then too high. The labels were made by the same coordinator who set the rules.
