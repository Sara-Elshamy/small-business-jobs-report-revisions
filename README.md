# How much do first-print small-business job numbers get revised? (Gusto 2026 reports)
**Data:** every 2026 Gusto Small Business Jobs Report release (January–October 2026), transcribed from the public pages. Each release restates recent months, so I lined up every vintage of every month.

## What I found
1. **Every first print from January to May 2026 was later revised down,** by about 47,500 jobs on average.
   - January's first print was +37,100 and its latest estimate is −62,000.
   - February went from +105,700 to +61,900.
   - March went from +119,400 to +76,500.
   - May went from +83,900 to +38,000.
2. **From June on, revisions became much smaller.**
   - Later months have had less time to be revised, so I also compared like with like: the first print against the very next release, for every month.
   - On that measure, the average absolute revision fell from about 26,900 jobs (December 2025 to May 2026) to about 5,900 (June to September 2026).
   - The shift lines up with the reports moving to seasonally adjusted figures weighted to BLS benchmarks.
3. **December 2025 was the exception.** It was revised **up**, from +47,900 to +77,100.

## Why it matters
A first print that is later revised by 45,000 jobs can flip the story ("hiring is booming" becomes "hiring is steady"). Publishing an uncertainty band with each first print, or a short revision history, would help readers weigh new numbers properly.

Files: `gusto_revisions.py` (reproducible), `gusto_revisions.png`, `gusto_revisions.csv`.

## Reproduce
```
python gusto_revisions.py
```
Requires Python 3 with pandas, numpy, matplotlib.

## Data
Figures transcribed from the public Gusto Small Business Jobs Reports (gusto.com/resources/gusto-insights), January-October 2026 releases.

---
*Independent analysis of public data by Sara Elshamy (M.S. Data Science, University of Rochester). Not affiliated with or endorsed by any company named here.*
