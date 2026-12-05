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

## Who gets invited?

SkillSelect doesn't publish invitation rates, so [`reports/invitation_chances.md`](reports/invitation_chances.md) estimates one from the snapshots:

> **invitation rate** = (INVITED + LODGED) / (SUBMITTED + INVITED + LODGED), pooled over the last 6 snapshots (Jun to Nov 2026)

It's the share of live EOIs that have reached an invitation. Use it to compare groups, not as anyone's personal odds. These are patterns in the data, not causes, and past rounds don't promise future ones.

**By visa:** 189 had the highest rate (8.8%), then 190 (4.4%), 491 family-sponsored (3.1%) and 491 state-nominated (3.0%).

![Invitation rate by points](reports/figures/chance_by_points.png)

**Points help, but less than you might expect.**
* **189:** the rate climbs from about 5% at 65 to 70 points to a peak of 16% at 80 points, then falls to 7 to 12% at 90 to 105. High-scoring EOIs are dominated by occupations that rarely get invited, which probably explains the dip.
* **190:** the rate rises steadily, from 4.5% at 80 points to 7 to 8% at 85 to 105 and 11% at 110.
* **491SNR:** stays low at every score, around 2 to 5%.

**Occupation matters most.** Among occupations with at least 500 live EOIs:

| Visa | Highest rates | Lowest rates (big occupations) |
|---|---|---|
| 189 | Solicitor 56%, Economist 54%, Environmental Research Scientist 52%, Carpenter 51% | Taxation Accountant 0.5%, Systems Analyst 0.6%, Software Engineer 1.6%, Civil Engineer 1.9% |
| 190 | Solicitor 36%, Veterinarian 36%, Air-con & Refrigeration Mechanic 32%, GP 30%, Plumber 29% | Hospital Pharmacist 0.4%, Retail Pharmacist 0.6%, Developer Programmer 1.4%, Analyst Programmer 1.7% |
| 491SNR | Solicitor 30%, Plumber 25%, Policy & Planning Manager 25%, Air-con Mechanic 24% | several with no invitations at all, e.g. Operating Theatre Technician, Librarian |

The occupations with the biggest pools (ICT, accounting, engineering) have some of the lowest rates. Trades, health, law and environmental science do much better.

![Points factors](reports/figures/chance_factors.png)

**Points factors:**
* **English:** superior English (20 points) has the biggest effect on 189, with a rate of 13.2% versus 4.4% with no English points.
* **STEM:** a specialist STEM degree lifts 189 from 8.6% to 15.2% and 190 from 4.3% to 10.2%.
* **Studying in Australia** matters most for the state visas.
  * Regional study: 190 rises from 3.6% to 10.2%, and 491SNR from 2.4% to 7.9%.
  * Australian study: 190 rises from 2.5% to 7.0%. States seem to favour applicants who are already onshore.
* **Partner points** (5 or 10) are linked to higher rates, especially for 189.
* **Professional Year** holders show *lower* rates (1.7% for 189). Professional Year mostly exists for accounting, ICT and engineering, which are low-invite occupations.
* **NAATI community language** makes almost no difference.

![By state](reports/figures/chance_by_state.png)

**By state:**
* **190:** highest in TAS (6.6%), QLD (5.8%) and NT (5.5%); lowest in ACT (3.3%) and NSW (3.8%).
* **491SNR:** highest in NT (4.9%) and TAS (4.3%); lowest in VIC (2.3%) and WA (2.4%).

Full tables, including state × points grids and the top and bottom 25 occupations per visa, are in [`reports/invitation_chances.md`](reports/invitation_chances.md). Run `python scripts/lookup.py <ANZSCO> --visa 190` to check one occupation.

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
src/skillselect/  Python package: load.py, analysis.py, chances.py, plots.py
scripts/
  make_report.py  rebuilds the charts, both reports and data/processed
  lookup.py       look up one occupation across visas
extract/
  extract_skillselect.js   browser-console script to re-extract the data
  bundle_to_csv.py         turns the downloaded file into data/raw/*.csv
reports/          charts, summary.md and invitation_chances.md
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

from skillselect import chances
chances.by_points()                               # invitation rate by points and visa
chances.factor_table()                            # with / without each points factor
chances.by_occupation("190").head(20)             # highest-rate occupations
chances.by_state_points("491SNR")                 # state x points grid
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
