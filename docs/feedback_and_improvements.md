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
| **Outcome** | **Four hypotheses now fully tested** (H1, H2, H4, H5) plus one documented deferral (H3). H4 additionally produced the strongest teaching result in the project: significant in all 10 cities yet practically negligible (ε² ≤ 0.023; the four room-type median ratings fall within 1–9 points of each other on a 0–100 scale). H5 surfaced a clean null finding on host acceptance rate (ρ −0.07 to +0.08). **Later closed: see F-03** — H3 is now tested on the complete Reviews extract. |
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

## F-03 · A truncated input caught, diagnosed and fixed before it reached the report

| | |
|---|---|
| **Trigger** | Feedback source: the supplied `Reviews.csv` contained 1,048,575 rows against the brief's 5,373,143 — discovered during the key-integrity check on 2026-12-08. |
| **Issue** | The extract was **not a random sample**: the file was sorted by `listing_id` ascending and cut at the end of that sort, so coverage ran 24.2% / 22.7% / **9.2%** across `listing_id` bands and 123,906 listings were never covered. Only 11.7% of listings had any review record, so review-activity conclusions would have been biased toward older listings. The brief's "160 duplicate `review_id`" check was also impossible on this file (it showed 0). |
| **Action** | (1) Declined to report any review-activity metric and deferred the affected hypothesis rather than publishing a biased result. (2) Proved the *direction* of the bias by comparing coverage across `listing_id` bands, which is what turned "the file is smaller" into "the sample is systematically biased". (3) Located the complete file in the original uploaded archive, installed it and re-verified every documented figure from its installed path: 5,373,143 rows, 5,372,983 distinct `review_id` values, 160 duplicated ids / 320 rows, 0 duplicated `(listing_id, review_id)` pairs, 0 orphan reviews. (4) Investigated the duplicates (each repeated id sits on a *different* listing → genuine distinct reviews, all rows retained, none deleted) and re-ran the full analysis on the complete data. |
| **Outcome** | H3 moved from deferred to tested (weak negative ρ ≈ −0.21 pooled, with the aggregation-entanglement caveat made explicit). Two success criteria that were open are now closed (13/13), the duplicate-review-ID question is answered, and the EDA covers review activity on the full extract. The audit trail for the truncation is preserved in `cleaning_log.md` §1.1 with the superseded copy kept locally and unpublished. |
| **Evidence** | `cleaning_log.md` §1.1 and §2.1; `outputs/tables/h3_review_activity_vs_score.csv`, `duplicate_review_ids.csv`; report §2, §6, §8. |

---

## F-04 · Self-audit before submission: consistency, privacy and reproducibility

| | |
|---|---|
| **Trigger** | Feedback source: a pre-submission self-audit on 2026-12-10 — every published file was checked line by line against the executed notebook and the exported tables, and every identifier in the repository was checked against the brief's "no unnecessary host or reviewer identifiers" rule. |
| **Issue** | Six classes of inconsistency survived the earlier work. **(A)** Stale wording still described the Reviews extract as truncated and H3 as deferred in the README, report, data-quality summary and notebook. **(B)** `docs/data_profile.txt` and one notebook cell published raw rows containing `host_id`, `host_since`, `host_location` and listing names; result tables printed p-values as `0.00e+00` (float64 underflow). **(C)** The extreme-price sensitivity check covered only 3 of the 10 cities while the README claimed the conclusions were unchanged everywhere. **(D)** Three passages claimed more than the evidence supports: "largely mechanical", "pricing anchor", and "about one rating point" for the H4 rating effect (the measured spread of the room-type **median** ratings is 1–9 points on a 0–100 scale). **(E)** The repository root still carried the assignment PDF and the working plan. **(F)** The setup section was Windows-only, did not say where reviewers get the four raw files, and shipped no pinned dependency set. |
| **Action** | **(A)** Rewrote every stale passage so the complete 5,373,143-row extract and the tested H3 result are stated; kept the truncation-and-recovery trail as an explicitly *resolved* history note rather than deleting it. **(B)** Removed the sample-row blocks from `scripts/00_inspect.py` and regenerated `docs/data_profile.txt`; changed the notebook to display only non-identifying columns; re-executed the notebook and re-exported the HTML. **(C)** Extended the sensitivity re-run to all 10 cities and reported the three effect-size bands that move at the margin. **(D)** Reworded the untested causal claims, corrected the H4 effect bound to ε² ≤ 0.023, replaced the "one rating point" claim with the measured 1–9 point spread, and made p-values that underflow float64 print as `< 0.001` while keeping the exact numeric value in `p_value`. **(E)** Deleted the assignment PDF, moved `Project.md` to `docs/project_requirements.md` (day-by-day plan removed) and corrected the project-structure diagram. **(F)** Added Windows and macOS/Linux commands side by side, the tested Python/OS versions, the raw-data provenance table and `requirements.lock.txt`. |
| **Outcome** | The repository is internally consistent, publishes no host or reviewer identifier values, and reproduces from a clean environment: the notebook runs end to end with 0 errors and regenerates every table and figure. **No statistical result changed** — the only table changes are the added `p_display` and `median_rating_spread` columns and full-precision `p_value` values. The three results that did move are reported plainly rather than smoothed over: Cape Town's ε² band (large → medium) and the capacity-ρ band in Istanbul, Rio de Janeiro and Bangkok. |
| **Evidence** | `README.md` §5 and §6; `reports/analytical_report.md` §2, §6, §8; `docs/data_quality_summary.md` §1, §3, §7; `docs/project_requirements.md`; `outputs/tables/sensitivity_extremes.csv`; `requirements.lock.txt`; `scripts/00_inspect.py`; `scripts/01_validate.py`; executed `notebooks/01_airbnb_trackB.ipynb` and `reports/01_airbnb_trackB.html`. |

---

## Open item carried forward

| # | Issue | Status | Action required |
|---|---|---|---|
| O-01 | ~~`Reviews.csv` truncated to 1,048,575 rows~~ | **✅ Closed (F-03)** | Complete file recovered, verified and now in use |
| O-02 | ~~`listing_id`-based coverage bias in the extract~~ | **✅ Closed (F-03)** | Resolved by using the complete extract |

---

## Feedback still awaited

| # | Source | Requested | Will be applied |
|---|---|---|---|
| O-03 | Track A / Track D owners | Agreed currency-labelling convention for shared KPI tables | Update `city_market_profile.csv` and the assistant's reference outputs |
| O-04 | Programme reviewers | Any rubric emphasis on effect-size reporting or presentation format | Adjust report emphasis / presentation outline |
