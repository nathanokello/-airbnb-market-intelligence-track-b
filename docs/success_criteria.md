# Success Criteria — Track B (Data Science)

Measurable criteria tied to this track, with the evidence that satisfies each one.
Re-runnable via `.\.venv\Scripts\python.exe scripts\01_validate.py`.

| # | Criterion (measurable) | Target | Actual | Evidence | Status |
|---|---|---|---|---|---|
| SC1 | Every headline count reconciles between two independent tools (pandas vs DuckDB) | 100% of counts match | 279,712 listings = 279,712; 0 orphan reviews; duplicate `listing_id` = 0 | `scripts/01_validate.py`, `docs/data_quality_summary.md` §2 | ✅ |
| SC2 | Every exported statistical result reproduces from the raw file | H1 (3 focal cities) + H2 (20 city/variable pairs) reproduce within tolerance | All reproduce | `scripts/01_validate.py` §3, `outputs/tables/h1_*.csv`, `h2_spearman.csv` | ✅ |
| SC3 | At least 3 hypotheses fully tested with H0/H1, test, assumptions, effect size, interpretation and limitations | ≥ 3 | **5 tested** (H1, H2, H3, H4, H5) | `reports/analytical_report.md` §4–6 | ✅ |
| SC4 | Every hypothesis reports an **effect size**, and practical significance is stated in words | 100% of hypotheses | ε² for H1/H4, ρ for H2/H3/H5; two explicit null/no-signal findings (acceptance rate; rating/review aggregation link) | Report §6; `outputs/tables/h4_*.csv`, `h5_*.csv`, `h3_*.csv` | ✅ |
| SC5 | No raw cross-currency price comparison appears in any output | 0 violations | 0 — every price statistic is within-city and labelled with its currency | Report §2/§3/§6; notebook Section 3 | ✅ |
| SC6 | At least 5 relevant visualisations exported at publication quality | ≥ 5 | **9** PNG figures at 300 dpi | `outputs/figures/` | ✅ |
| SC7 | The notebook runs top-to-bottom on a clean environment with no errors | 0 errors | 0 errors (executed via `nbconvert --execute`) | `notebooks/01_airbnb_trackB.ipynb`, `reports/01_airbnb_trackB.html` | ✅ |
| SC8 | Every cleaning decision is documented with count, decision and reason | 100% of decisions logged | 9 decisions logged | `cleaning_log.md` | ✅ |
| SC9 | Conclusions survive removal of extreme prices (sensitivity check) | Direction and significance unchanged | **All 10 cities** checked: no result changes direction or loses significance; three effect-size bands move at the margin (Cape Town ε² large → medium; Istanbul, Rio de Janeiro, Bangkok ρ band down one step) | `outputs/tables/sensitivity_extremes.csv`; report §6 | ✅ |
| SC10 | Review-activity claims are based on the complete Reviews dataset | 5,373,143 rows | **5,373,143 rows** — the truncated first copy was diagnosed (non-random, 9.2% coverage on high-id listings), the complete file recovered from the original archive and re-verified before analysis | `cleaning_log.md` §1.1; report §2 | ✅ |
| SC11 | The 160 duplicate `review_id` values are investigated and their treatment documented | Investigation complete | **160 ids / 320 rows** — each repeated id sits on a *different* listing; `(listing_id, review_id)` pair unique; all rows retained, none deleted | `cleaning_log.md` §2.1; `outputs/tables/duplicate_review_ids.csv`; report §2 | ✅ |
| SC12 | No host or reviewer identifiers are exposed in any output | 0 identifiers in outputs | 0 — outputs contain aggregates only | `outputs/tables/*.csv` | ✅ |
| SC13 | Five hypotheses tested with effect sizes and interpretations | ≥ 3 | **5 tested** (H1, H2, H3, H4, H5) | Report §4–6 | ✅ |

## Summary

**13 of 13 criteria met.**

Both previously open items were closed by recovering and verifying the complete Reviews extract; no
open data items remain.

## Additional delivery checks (final submission list)

| Check | Status |
|---|---|
| Reproducible Python notebook | ✅ `notebooks/01_airbnb_trackB.ipynb` |
| Data-quality summary | ✅ `docs/data_quality_summary.md` |
| ≥ 5 visualisations | ✅ 9 figures |
| Statistical analysis report (9 sections) | ✅ `reports/analytical_report.md` |
| Findings and recommendations | ✅ 7 evidence-linked recommendations |
| Reproduction instructions | ✅ `README.md` §5, `requirements.txt` |
| README (purpose, tools, setup, methodology, assumptions, limitations) | ✅ `README.md` |
| Evidence of inspection, validation and testing | ✅ `cleaning_log.md`, `scripts/01_validate.py`, `docs/data_quality_summary.md` |
| Clear file names and folder structure | ✅ |
| Evidence of individual contribution and collaboration | ✅ `docs/contribution_and_collaboration.md` |
| Record of improvements after feedback | ✅ `docs/feedback_and_improvements.md` |
| Recorded presentation (5–10 min) | ⬜ **user action** — local materials, not published |
| GitHub repository updated | ✅ live and public — `github.com/nathanokello/-airbnb-market-intelligence-track-b` |
| LinkedIn + X posts | ⬜ **user action** — local drafts, not published |
