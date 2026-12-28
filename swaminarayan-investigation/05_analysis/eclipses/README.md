# Eclipses seen from Gujarat, 1781–1869

`visible.csv` is written by `python3 code/eclipses.py` (PyEphem). One row for each eclipse and place (Gadhada, Vadodara, Bhuj). Times are local mean time.

| Column | Meaning |
|---|---|
| `kind` | lunar total, partial or penumbral; solar |
| `date_local_max`, `begins_local`, `ends_local` | time of the middle, first and last contact; for the Sun only the part above the horizon |
| `magnitude` | part of the diameter covered. For penumbral eclipses, the part inside the outer half-shadow |
| `seen` | whole, part or below the horizon |
| `altitude_at_max` | height of the Moon or Sun in degrees |

**Check.** Ten eclipses of the Moon between 1822 and 1848 were compared with NASA's *Five Millennium Catalog* (EXT058). Magnitudes agree within about 0.015 and times within a few minutes. The solar list was compared with EXT059 for the years used in case D38.

**Order of work.** The stories were read first and the sky was computed afterwards. This is an exploratory comparison.

**What a match means.** An eclipse on the right day confirms the day. It does not confirm anything else in the story.
