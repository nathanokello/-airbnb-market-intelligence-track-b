# Success Criteria — Track B (Data Science)

Measurable criteria tied to this track, with the evidence that satisfies each one.
Re-runnable via `.\.venv\Scripts\python.exe scripts\01_validate.py`.

| # | Criterion (measurable) | Target | Actual | Evidence | Status |
|---|---|---|---|---|---|
| SC1 | Every headline count reconciles between two independent tools (pandas vs DuckDB) | 100% of counts match | 279,712 listings = 279,712; 0 orphan reviews; duplicate `listing_id` = 0 | `scripts/01_validate.py`, `docs/data_quality_summary.md` §2 | ✅ |
| SC2 | Every exported statistical result reproduces from the raw file | H1 (3 focal cities) + H2 (20 city/variable pairs) reproduce within tolerance | All reproduce | `scripts/01_validate.py` §3, `outputs/tables/h1_*.csv`, `h2_spearman.csv` | ✅ |
| SC3 | At least 3 hypotheses fully tested with H0/H1, test, assumptions, effect size, interpretation and limitations | ≥ 3 | **4 tested** (H1, H2, H4, H5) + 1 deferred (H3) | `reports/analytical_report.md` §4–6 | ✅ |
| SC4 | Every hypothesis reports an **effect size**, and practical significance is stated in words | 100% of hypotheses | ε² for H1/H4, ρ for H2/H5; one explicit null finding (acceptance rate) | Report §6; `outputs/tables/h4_*.csv`, `h5_*.csv` | ✅ |
| SC5 | No raw cross-currency price comparison appears in any output | 0 violations | 0 — every price statistic is within-city and labelled with its currency | Report §2/§3/§6; notebook Section 3 | ✅ |
| SC6 | At least 5 relevant visualisations exported at publication quality | ≥ 5 | **9** PNG figures at 300 dpi | `outputs/figures/` | ✅ |
| SC7 | The notebook runs top-to-bottom on a clean environment with no errors | 0 errors | 0 errors (executed via `nbconvert --execute`) | `notebooks/01_airbnb_trackB.ipynb`, `reports/01_airbnb_trackB.html` | ✅ |
| SC8 | Every cleaning decision is documented with count, decision and reason | 100% of decisions logged | 9 decisions logged | `cleaning_log.md` | ✅ |
| SC9 | Conclusions survive removal of extreme prices (sensitivity check) | Direction and significance unchanged | ε² and ρ materially unchanged in all 3 focal cities | `outputs/tables/sensitivity_extremes.csv` | ✅ |
| SC10 | Review-activity claims are based on the complete Reviews dataset | 5,373,143 rows | **1,048,575 rows supplied** — H3 deferred, documented, not fabricated | `cleaning_log.md` §1.1, report §2 & §8 | ❌ **OPEN** |
| SC11 | The 160 duplicate `review_id` values are investigated and their treatment documented | Investigation complete | Not verifiable on the truncated extract | `cleaning_log.md` §2 (K5) | ❌ **OPEN** |
| SC12 | No host or reviewer identifiers are exposed in any output | 0 identifiers in outputs | 0 — outputs contain aggregates only | `outputs/tables/*.csv` | ✅ |

## Summary

**10 of 12 criteria met. 2 open, both blocked by a single cause: the truncated `Reviews.csv`.**

Both open items are documented rather than hidden, and neither affects the completed hypotheses
(H1, H2, H4, H5) or any price-based finding. Supplying the complete `Reviews.csv` closes both.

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
| Recorded presentation (5–10 min) | ⬜ **user action** — script at `presentation/outline.md` |
| GitHub repository updated | ⬜ **user action** — local repo ready, no remote yet |
| LinkedIn + X posts | ⬜ **user action** — drafts at `docs/social_posts.md` |
