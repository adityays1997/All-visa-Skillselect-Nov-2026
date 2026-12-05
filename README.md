# SkillSelect EOI data: all visas, Dec 2024 to Nov 2026

Every Expression of Interest (EOI) statistic from the Department of Home Affairs' public [SkillSelect EOI dashboard](https://immi.homeaffairs.gov.au/visas/working-in-australia/skillselect), for **all nine visa streams** and **all 24 monthly snapshots** (December 2024 to November 2026), as plain CSVs, plus a small Python package for analysing them.

The dashboard only shows one filter combination at a time and has no bulk download. This repo has the whole thing: about 327,000 rows across 15 tables, broken down by visa, status, nominated state, points, occupation and each points-test factor.

> The dashboard showed a notice that its 2 December 2026 refresh would be its last data update.

| Visa | Stream | Code used here |
|---|---|---|
| 189 | Skilled Independent (Points-Tested) | `189` |
| 190 | Skilled Nominated (state sponsored) | `190` |
| 491 | Skilled Work Regional, state/territory nominated | `491SNR` |
| 491 | Skilled Work Regional, family sponsored | `491FSR` |
| 188 | Business Innovation / Investor / Significant Investor / Entrepreneur | `188BI`, `188INV`, `188SIG`, `188EV` |
| 132 | Business Talent, Significant Business History | `132SBH` |

![Pool by visa](reports/figures/pool_trend.png)

## Snapshot at 30 November 2026

| Visa | In the pool (SUBMITTED) | INVITED | LODGED | HOLD | CLOSED |
|---|---:|---:|---:|---:|---:|
| 491SNR | 437,303 | 2,750 | 10,433 | 4,978 | 436,314 |
| 190 | 402,752 | 6,080 | 11,875 | 5,033 | 468,212 |
| 189 | 165,454 | 11,304 | 11,654 | 5,272 | 214,159 |
| 491FSR | 9,137 | 99 | 231 | 52 | 7,874 |
| Business (188 / 132) | 0 | 0 | <20 | 0 | about 460 |

* **189 has the most EOIs in invited status** (11.3k) despite the smallest of the three main pools.
* **Invited points differ by visa.** The most common score among invited EOIs is 75 for 189, 80 for 190 and 90 for 491SNR. 491 includes 15 points for the regional nomination, so its scores run higher.
* **WA has the biggest 491SNR pool** (115k); **NSW has the biggest 190 pool** (95k).
* **Most common occupation in the pool:** Software Engineer, with about 50,500 EOIs across 189, 190 and 491SNR. Early Childhood Teacher (41.9k) and Civil Engineer (39.6k) come next.
* **Business visas:** almost every remaining 188/132 EOI is CLOSED, with nothing waiting in the pool.

| | |
|---|---|
| ![Invited now](reports/figures/invited_now.png) | ![Invited points](reports/figures/invited_points.png) |
| ![State pools](reports/figures/state_pools.png) | ![Top occupations](reports/figures/top_occupations.png) |

Full tables, including by-state points for 190 and 491SNR, are in [`reports/summary.md`](reports/summary.md).

## Read this before using the numbers

* **EOIs, not people.** One person can have several EOIs, often one per visa.
* **States add up to more than the total.** An EOI can nominate several states (or `ANY`). 189 and 491FSR have no nominated state.
* **Small counts are hidden.** Anything under 20 shows as `<20`. The loader flags these as `masked` and gives lower and upper bounds (1 and 19), so sums stay honest.
* **Month-end snapshots, not flows.** `INVITED` is how many EOIs were in invited status on the last day of the month, not invitations issued in that month.
* **Points are current scores, not invitation cut-offs.** A few invited EOIs show scores below the 65-point pass mark, probably because a score changed after the invitation (age, for example). Treat the lowest invited score as a rough signal only.
* **Early months.** The pool grows fast from December 2024, which probably reflects when the dashboard's series starts as well as real demand.

## What's in the repo

```
data/
  raw/            15 CSVs exactly as exported ("<20" kept)
    _metadata.json  source, extraction time, row counts
  processed/      same tables, typed, with visa code, masked / lo / hi columns (.csv.gz)
src/skillselect/  Python package: load.py, analysis.py, plots.py
scripts/
  make_report.py  rebuilds the charts, reports/summary.md and data/processed
  lookup.py       look up one occupation across visas
extract/
  extract_skillselect.js   browser-console script to re-extract the data
  bundle_to_csv.py         turns the downloaded file into data/raw/*.csv
reports/          charts and summary tables
tests/            data checks (pytest)
```

### Tables

Every table has `as_at_month`, `visa_type`, `eoi_status` and `eoi_count`.

| Table | Extra columns | Months | Rows |
|---|---|---|---:|
| `eoi_by_status` | none | all 24 | 635 |
| `eoi_by_state` | nominated_state | all 24 | 3,079 |
| `eoi_by_points` | points | all 24 | 8,604 |
| `eoi_by_state_points` | nominated_state, points | all 24 | 33,734 |
| `eoi_by_occupation` | occupation (6-digit ANZSCO) | all 24 | 99,897 |
| `eoi_by_occupation_group` | occupation_group (4-digit unit group) | all 24 | 50,363 |
| `eoi_by_english_test_score` | english_test_score (0 / 10 / 20) | all 24 | 1,668 |
| `eoi_by_partner_skills` | partner_skills (0 / 5 / 10) | all 24 | 1,583 |
| `eoi_by_australian_study` | australian_study (Y/N) | all 24 | 1,112 |
| `eoi_by_professional_year` | professional_year (Y/N) | all 24 | 1,104 |
| `eoi_by_specialist_education` | specialist_education (Y/N) | all 24 | 1,089 |
| `eoi_by_regional_study` | regional_study (Y/N) | all 24 | 1,114 |
| `eoi_by_community_language` | community_language (Y/N) | all 24 | 1,112 |
| `latest_occ_state_points` | occupation, nominated_state, points | Nov 2026 | 121,154 |
| `latest_by_month_submitted` | month_submitted | Nov 2026 | 887 |

## Quick start

```bash
git clone https://github.com/adityays1997/All-visa-Skillselect-Nov-2026.git
cd All-visa-Skillselect-Nov-2026
pip install -r requirements.txt

python scripts/make_report.py                          # rebuild charts + summary
python scripts/lookup.py 261313                        # Software Engineer, every visa
python scripts/lookup.py 254499 --visa 491SNR --state SA
python scripts/lookup.py "civil engineer"              # search by name
pytest -q
```

From Python:

```python
import sys; sys.path.insert(0, "src")
from skillselect import load_table, analysis

load_table("eoi_by_points", visa=["189", "190"])   # tidy DataFrame, filtered
analysis.overview()                               # every visa x status, latest month
analysis.pool_trend()                             # months x visa
analysis.invited_points_share()                   # points profile of invited EOIs
analysis.state_snapshot("491SNR")                 # one visa by state
analysis.invited_points_by_state("190")           # lowest / median invited score by state
analysis.occupation_snapshot(visa="189", top=20)  # biggest occupations in the pool
analysis.lookup("233211", visa="190", state="VIC")
```

## Re-extracting

1. Open the SkillSelect EOI dashboard in Chrome or Firefox and wait for it to load.
2. Open DevTools → Console, paste [`extract/extract_skillselect.js`](extract/extract_skillselect.js) and press Enter. It takes a few minutes and downloads `skillselect_all_visas_eoi_data.json`.
3. Run `python extract/bundle_to_csv.py ~/Downloads/skillselect_all_visas_eoi_data.json`, then `python scripts/make_report.py`.

The script uses the dashboard's own published "Count EOIs" measure, so the Department's `<20` suppression is kept exactly.

## Source and licence

**Data:** Source: Australian Government Department of Home Affairs, SkillSelect EOI data (data current to 30/11/2026, extracted 5 December 2026). Licensed under [Creative Commons Attribution 3.0 Australia (CC BY 3.0 AU)](https://creativecommons.org/licenses/by/3.0/au/), as set out on the Department's [copyright and disclaimer](https://www.homeaffairs.gov.au/access-and-accountability/using-our-website/copyright-and-disclaimer) page.

Changes made: tables were exported from the dashboard and split into CSVs, and the `data/processed` copies add typed columns, a short visa code and `masked` / lower / upper bound columns. Counts are otherwise unchanged, and small counts stay hidden as `<20`, exactly as the Department publishes them. If you reuse the data, please keep the same attribution.

This project is not affiliated with or endorsed by the Department of Home Affairs. Nothing here is migration advice. Check the official SkillSelect pages before making decisions.

**Code:** MIT License (see `LICENSE`). The MIT licence covers the code only, not the data.

See also: [skillselect-190-eoi-data](https://github.com/adityays1997/skillselect-190-eoi-data), the earlier 190-only version.
