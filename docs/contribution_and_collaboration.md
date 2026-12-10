# Individual Contribution & Collaboration

**Project:** Airbnb Market Intelligence — Track B (Data Science)
**Programme:** AnalystLab Africa Experience Lab, Week 1, Batch G

---

## 1. My contribution (Track B — Data Science)

| # | Activity | What I produced | Artefact |
|---|---|---|---|
| 1 | Environment & structure | Virtual environment, pinned dependencies, folder structure, `.gitignore` excluding raw data | `.venv/`, `requirements.txt`, `.gitignore` |
| 2 | Dataset inspection | Schema-agnostic profiler; shape, dtypes, nulls, distinct counts, samples | `scripts/00_inspect.py`, `docs/data_profile.txt` |
| 3 | Key & relationship validation | PK uniqueness, FK integrity, orphan checks, cross-tool reconciliation | `scripts/01_validate.py`, `docs/data_quality_summary.md` §2 |
| 4 | Duplicate review-ID investigation | Determined the first Reviews copy was truncated (2²⁰−1 rows) and **non-randomly** so (24% / 23% / 9% coverage by `listing_id` band); recovered and verified the complete 5,373,143-row file; established that the 160 repeated `review_id`s sit on *different* listings and are therefore genuine distinct reviews — all rows retained, none deleted | `cleaning_log.md` §1.1, §2.1 |
| 5 | Cleaning & decision logging | 9 documented decisions with counts, rationale and validation evidence | `cleaning_log.md` |
| 6 | EDA | Per-city price distributions, room/property mix, missingness, review scores, capacity-price relationship | Notebook §3–4, `outputs/figures/` (9 figures) |
| 7 | Hypothesis testing | H1 (Kruskal–Wallis + Dunn), H2 (Spearman), H3 (Spearman, review activity), H4 (Kruskal–Wallis + Dunn), H5 (Spearman) with effect sizes; duplicate review-IDs investigated and documented rather than deleted | Notebook §5–6, `outputs/tables/h1–h5*.csv` |
| 8 | Robustness | Per-city extreme-price flagging and sensitivity re-run | `outputs/tables/sensitivity_extremes.csv` |
| 9 | Reporting | 9-section analytical report, data-quality summary, success criteria, cleaning log, README | `reports/analytical_report.md` and `docs/` |
| 10 | Communication assets | Presentation script (9 slides, ~8 min) and LinkedIn/X drafts | Local-only working files — intentionally not published to this repository |

**Tools used:** Python 3.14, pandas, NumPy, SciPy, DuckDB, Polars, Matplotlib, Seaborn, statsmodels,
scikit-posthocs, JupyterLab, Git. **Microsoft Excel was not used at any stage.**

---

## 2. How my work supports the shared platform

The brief states that all five tracks feed one platform and that interns must **not** claim
integration they have not performed.

| My output | Which other track can consume it | How |
|---|---|---|
| `outputs/tables/city_market_profile.csv` | **Track A (Analytics)** | Listing counts, median/Q1/Q3/P95 price and currency per city — dashboard-ready KPIs |
| `outputs/tables/missing_values.csv` | **Track A, C, D** | Per-column completeness for any filter or validation logic |
| `outputs/tables/h1_all_cities.csv`, `h2_spearman.csv` | **Track D (GenAI)** | Validated, pre-computed statistics the assistant can cite instead of inventing |
| `docs/data_quality_summary.md` | **Track A, C, D, E** | Shared definition of what the data can and cannot support |
| `cleaning_log.md` | **Track E (PM)** | Evidence for data-quality risk mitigation and quality gates |

**What I am *not* claiming:** I have not consumed, integrated or tested any other track's outputs.
The tables above are **available** for the other tracks to use; no integration has been performed or
verified by me. The dashboard (Track A), price model (Track C) and AI assistant (Track D) remain
independent until their owners connect them.

---

## 3. Collaboration

| Aspect | Evidence |
|---|---|
| Shared definitions | Listing count, advertised price, room type, property type, review count and review activity are used with one documented meaning in `docs/data_quality_summary.md` and the report, so Track A's KPIs and Track D's answers cannot drift apart |
| Currency rule | The within-city-only price rule is stated in `README.md`, `cleaning_log.md` and the report, so other tracks cannot accidentally publish a cross-currency comparison |
| Handover readiness | Every artefact is folder-organised, named consistently and reproducible from `requirements.txt` + `scripts/01_validate.py` |
| Open item shared transparently | The Reviews truncation was diagnosed, documented and resolved; the recovery trail is in `cleaning_log.md` §1.1 so other tracks can rely on the review aggregates now in `outputs/tables/` |

---

## 4. Reflection on working standards

**What I would do differently with more time:** obtain the complete `Reviews.csv` before starting
analysis so the review-activity hypothesis could be tested from the outset rather than deferred (it
was recovered and tested later — see F-03), and add an automated regression-test suite so the
validation script asserts values rather than recomputing them.
