# Feedback & Improvements Log

**Project:** Airbnb Market Intelligence — Track B (Data Science)
**Purpose:** evidence of meaningful improvements made to the work during the project, as required by
the final submission list ("Record of improvements made after feedback").

This log records two kinds of entry:
- **F-entries** — improvements triggered by feedback (from reviewers, peers or the brief itself).
- **S-entries** — self-directed improvements found by re-checking my own work.

---

## F-01 · Brief compliance check → hypothesis count restored

| | |
|---|---|
| **Trigger** | Feedback source: the Track B brief — *"Develop at least three hypotheses."* Self-audit against the brief on 2026-12-08 revealed that with the Reviews file truncated, only **H1 and H2 were tested** (H3 deferred), i.e. two of the three required. |
| **Issue** | Non-compliant: a submission with two completed hypothesis tests risks failing the "at least 3" criterion regardless of the quality of the work. |
| **Action** | Added two further hypotheses testable entirely from `Listings.csv`: **H4** (do listing-level review scores differ across room types within a city? Kruskal–Wallis + Dunn) and **H5** (are host response/acceptance indicators associated with review scores? Spearman). |
| **Outcome** | **Four hypotheses now fully tested** (H1, H2, H4, H5) plus one documented deferral (H3). H4 additionally produced the strongest teaching result in the project: significant in all 10 cities yet practically negligible (ε² ≤ 0.02, ~1 rating point). H5 surfaced a clean null finding on host acceptance rate (ρ −0.07 to +0.08). |
| **Evidence** | Notebook §5 (H4, H5); `outputs/tables/h4_review_scores_by_room_type.csv`, `h5_host_indicators_vs_rating.csv`; report §4 and §6. |

---

## F-02 · Data-dictionary definitions changed four analytical decisions

| | |
|---|---|
| **Trigger** | Feedback source: brief Task 2 requirement to *"review the two data dictionaries"* — completed on 2026-12-08 rather than assumed from column names. |
| **Issue** | Four definitional facts were not visible from column names alone: `price` is *"in each country's currency"*; `review_scores_rating` is **out of 100** while the six sub-scores are **out of 10**; `host_response_rate`/`host_acceptance_rate` are documented as percentages but stored as **proportions in [0,1]**; and **no `number_of_reviews` field exists**. |
| **Action** | Recorded every definition that changes a decision in `cleaning_log.md` §1.0; corrected the report wording so host indicators are never described as "0–100%"; confirmed the overall rating (not sub-scores) is tested in H4; confirmed H3 depends entirely on `Reviews.csv`. |
| **Outcome** | Prevented three potential reporting errors (scale mixing, 100× percentage misstatement, use of a non-existent column) and justified the within-city-only currency rule from the data's own documentation. |
| **Evidence** | `cleaning_log.md` §1.0; `reports/analytical_report.md` §2. |

---

## S-01 · Reviews truncation diagnosed as **non-random**, not just smaller

| | |
|---|---|
| **Trigger** | Self-check: verifying whether the truncated Reviews extract was a random sample before deciding whether any review metric could be reported. |
| **Issue** | Initial finding was only "1,048,575 rows = 2²⁰−1, file cut at the 1,048,576-line boundary" — which describes the *size* problem but not its *direction*. A random 19.5% sample and a sorted-tail truncation have very different consequences. |
| **Action** | Compared `listing_id` coverage by band and confirmed the file is sorted by `listing_id` ascending and cut at the end of that sort: coverage 24.2% (id < 1M), 22.7% (1M–10M), **9.2%** (≥ 10M), with **123,906 listings never covered**. Only 32,737 of 279,712 listings (11.7%) have any review record. |
| **Outcome** | Strengthened the justification for deferring H3 from "the file is smaller" to "the sample is **systematically biased toward older listings**". Added to `cleaning_log.md` §1.1, `docs/data_quality_summary.md` §1 and report §2/§8. Also documented a second trap: a naive join of Listings to Reviews shifts the mean price from 608.79 to 108.10 (fan-out), so review data must be aggregated to listing level before joining. |
| **Evidence** | `cleaning_log.md` §1.1; `docs/data_quality_summary.md` §1; report §2, §8. |

---

## S-02 · Effect-size labelling corrected before it reached the report

| | |
|---|---|
| **Trigger** | Self-check of the first exported `h1_all_cities.csv`. |
| **Issue** | The ε² labelling function collapsed the "medium" and "large" bands, labelling every ε² ≥ 0.06 as "large" — so Paris (0.083) and Sydney (0.427) carried the same label. |
| **Action** | Rewrote the classifier with the three conventional cut-offs (0.01 / 0.06 / 0.14), re-ran the notebook and corrected the narrative in report §6. |
| **Outcome** | The report now distinguishes Bangkok (small, 0.05), Paris (medium, 0.08) and Sydney/New York (large, 0.41–0.43) — which is the point of reporting effect sizes at all. |
| **Evidence** | `outputs/tables/h1_all_cities.csv`; report §6. |

---

## S-03 · Independent validation script added

| | |
|---|---|
| **Trigger** | The brief's final submission list requires *"evidence of data inspection, validation and testing"*; the notebook asserted its own results but did not independently re-derive them. |
| **Issue** | A number computed twice by the same code path is not evidence. |
| **Action** | Added `scripts/01_validate.py`, which re-derives headline counts with DuckDB rather than pandas, recomputes every exported H1 and H2 statistic from the raw file and asserts it matches the saved tables, checks deliverable presence, and **fails loudly on the known Reviews gap** rather than passing silently. |
| **Outcome** | 12 of 13 checks pass automatically; the single failure is the documented open item (Reviews row count), so the repository reports its own readiness honestly. |
| **Evidence** | `scripts/01_validate.py`; run with `.\.venv\Scripts\python.exe scripts\01_validate.py`. |

---

## Open item carried forward

| # | Issue | Status | Action required |
|---|---|---|---|
| O-01 | `Reviews.csv` truncated to 1,048,575 of 5,373,143 rows, non-randomly | **Open** | Obtain the complete file, re-run the review cells (they auto-detect completeness), then complete H3 and verify the 160 duplicate `review_id` values |
| O-02 | `listing_id`-based coverage bias in the current extract | Documented | Resolved automatically by O-01 |

---

## Feedback still awaited

| # | Source | Requested | Will be applied |
|---|---|---|---|
| O-03 | Track A / Track D owners | Agreed currency-labelling convention for shared KPI tables | Update `city_market_profile.csv` and the assistant's reference outputs |
| O-04 | Programme reviewers | Any rubric emphasis on effect-size reporting or presentation format | Adjust report emphasis / presentation outline |
