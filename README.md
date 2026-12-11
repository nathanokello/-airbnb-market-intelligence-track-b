# Airbnb Market Intelligence — Pricing, Location & Listing Characteristics

**Programme:** AnalystLab Africa Experience Lab — Week 1
**Track:** B — Data Science
**Deadline:** Sunday, 13 December 2026, 11:59 PM WAT
**Author:** Nathan Okello · **Repo:** https://github.com/nathanokello/-airbnb-market-intelligence-track-b

Statistical investigation of how advertised Airbnb prices vary by room type, capacity and
review activity across 10 major cities — using listings and historical review records.

| Link | What it is |
|---|---|
| [Repository](https://github.com/nathanokello/-airbnb-market-intelligence-track-b) | This project — code, notebook, figures, report |
| [Executed notebook (HTML)](reports/01_airbnb_trackB.html) | The full analysis with outputs, open in any browser |
| [Analytical report](reports/analytical_report.md) | 9-section written report |
| [Data-quality summary](docs/data_quality_summary.md) | Integrity checks, missingness, price validity |
| [Success criteria](docs/success_criteria.md) | 13 measurable criteria with evidence and status |


> **Scope note:** prices are *advertised* prices in local currencies, not booking revenue.
> No cross-city raw-price comparisons are made. Findings describe *associations*, not causation.

---

## 1. Purpose

Stakeholders need a structured, evidence-based view of how listing characteristics (room type,
accommodation capacity, property type), location and review activity relate to advertised prices
in each city. This project supplies that view with reproducible Python analysis, statistical tests
with effect sizes, and a written analytical report.

**Intended users:** market analysts, prospective hosts, and platform strategy teams evaluating
individual city markets.

## 2. Research questions

- **Primary:** How does advertised price vary by room type *within* individual cities?
- **Supporting 1:** Are bedrooms / accommodation capacity associated with advertised price?
- **Supporting 2:** Do listing-level review scores differ across room types within a city?
- **Supporting 3:** Are host response / acceptance indicators associated with review scores?
- **Supporting 4:** Is review activity associated with review scores? — Yes, **weakly and negatively**:
  pooled Spearman ρ = −0.205, per-city ρ from −0.032 to −0.279 (n = 188,306 rated listings that
  have at least one review).

Hypotheses (H0/H1), tests and effect sizes are documented in the notebook and report.

## 3. Tools

Python 3.14 · pandas · NumPy · SciPy · DuckDB · Matplotlib · Seaborn · statsmodels ·
scikit-posthocs · Jupyter. **Microsoft Excel is not used.**

## 4. Project structure

```
-airbnb-market-intelligence-track-b/
├── data/
│   ├── raw/            # original CSVs — never edited, never committed
│   └── processed/      # cleaned working copies (parquet, gitignored)
├── notebooks/          # reproducible analysis notebook (executed)
├── scripts/            # data inspection + independent validation
├── outputs/
│   ├── figures/        # exported charts (300 dpi)
│   └── tables/         # exported result tables
├── reports/            # analytical report + executed notebook (HTML)
├── docs/               # data quality, success criteria, brief of record
├── cleaning_log.md     # every cleaning decision
├── requirements.txt    # readable minimum dependency set
├── requirements.lock.txt # exact versions that ran the notebook
└── README.md
```

## 5. Setup & reproduction

**Tested environment.** Python **3.14.3** on **Windows 11 Pro (64-bit)** — those are the versions
that produced every committed result. The exact dependency set is pinned in
`requirements.lock.txt`; `requirements.txt` is the readable minimum. The analysis itself
(pandas + DuckDB) is platform-independent.

### 5.1 Where the raw data comes from

The four source files are **not in this repository** — they are the dataset supplied with the
AnalystLab Africa Week 1 Track B brief. Obtain them from the programme's shared dataset, then copy
them into `data/raw/`:

| File | Rows | Used for |
|---|---:|---|
| `Listings.csv` | 279,712 | listing, host, price, location and score fields |
| `Reviews.csv` | 5,373,143 | review activity (handled out-of-core with DuckDB) |
| `Listings_data_dictionary.csv` | 33 | field definitions (brief filename: `Listings_data_dictionary(1).csv`) |
| `Reviews_data_dictionary.csv` | 4 | field definitions (brief filename: `Reviews_data_dictionary(1).csv`) |

`data/raw/` is gitignored, so no raw data is ever published. The notebook detects the `Reviews.csv`
row count automatically and will not report review-based results unless the file is the complete
5,373,143-row extract.

### 5.2 Create the environment

| Step | Windows (PowerShell) | macOS / Linux (bash) |
|---|---|---|
| 1. Create a virtual environment | `python -m venv .venv` | `python3 -m venv .venv` |
| 2. Activate it | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| 3. Install dependencies | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` | `python -m pip install -r requirements.txt` |
| 4. (Optional) pin the exact tested versions | `.\.venv\Scripts\python.exe -m pip install -r requirements.lock.txt` | `python -m pip install -r requirements.lock.txt` |
| 5. Open the notebook interactively | `.\.venv\Scripts\jupyter-lab notebooks/` | `jupyter-lab notebooks/` |

### 5.3 Run the notebook top to bottom (headless)

**Windows — PowerShell**

```powershell
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace `
  notebooks\01_airbnb_trackB.ipynb --ExecutePreprocessor.timeout=1200
```

**macOS / Linux — bash**

```bash
python -m nbconvert --to notebook --execute --inplace \
  notebooks/01_airbnb_trackB.ipynb --ExecutePreprocessor.timeout=1200
```

Then re-export the HTML copy of the executed notebook:

```powershell
# Windows — PowerShell
.\.venv\Scripts\python.exe -m nbconvert --to html --output-dir reports notebooks\01_airbnb_trackB.ipynb
```

```bash
# macOS / Linux — bash
python -m nbconvert --to html --output-dir reports notebooks/01_airbnb_trackB.ipynb
```

A full run takes about 4–6 minutes on the tested machine and rewrites `outputs/figures/` and
`outputs/tables/` in place. A pre-rendered HTML copy is already committed at
`reports/01_airbnb_trackB.html`.

### 5.4 Validate the published numbers

```powershell
# Windows — PowerShell
.\.venv\Scripts\python.exe scripts\01_validate.py
```

```bash
# macOS / Linux — bash
python scripts/01_validate.py
```

The script re-derives the headline counts with DuckDB rather than pandas and recomputes the
exported H1/H2 statistics from the raw file, so a reviewer can confirm the tables without trusting
the notebook.

## 6. Methodology (summary)

1. **Audit** — schemas, uniqueness, join integrity, duplicate review ids, missing values.
2. **Clean** — parse prices, flag invalid/extreme values, document every decision.
3. **EDA** — per-city price distributions, room/property mix, review scores and activity.
4. **Test** — Kruskal–Wallis + Dunn (room type → price), Spearman (capacity ↔ price,
   review count ↔ score), with assumption checks and effect sizes.
5. **Report** — 9-section analytical report, limitations, recommendations.

### Key findings (complete dataset — 279,712 listings and 5,373,143 reviews)

- **Room type separates price in all 10 cities** (Kruskal–Wallis, p < 0.001). Practical effect size
  ranges from small (Bangkok ε²=0.05) and medium (Paris ε²=0.08) to large (New York 0.41, Sydney 0.43).
- **Capacity is moderately to strongly associated with advertised price in every city**: Spearman ρ
  for `accommodates` 0.31–0.68 and for `bedrooms` 0.37–0.67 across cities.
- **Room-type ordering is market-specific** — Cape Town and Bangkok do not follow the Paris/New York
  pattern, so city-level generalisations are unsafe.
- **Ratings barely differ by room type**: significant in all 10 cities, but ε² ≤ 0.023 — the four
  room-type median ratings fall within 1–9 points of each other on a 0–100 scale. A textbook
  "statistically significant, practically negligible" result.
- **Host response rate is weakly linked to ratings** (ρ 0.03–0.17, consistent direction);
  **host acceptance rate shows no measurable relationship** (null finding, ρ −0.07 to +0.08).
- **Robust to extremes**: removing per-city `Q3 + 3·IQR` outliers in **all 10 cities** leaves every
  conclusion intact — no result changes direction or loses significance. Three effect-size bands
  move at the margin: Cape Town's ε² drops from large to medium (0.141 → 0.136), and the capacity
  ρ band drops one step in Istanbul, Rio de Janeiro and Bangkok.
- **Review activity is weakly *negatively* associated with ratings** (ρ −0.03 to −0.28 across all 10
  cities; pooled ρ = −0.205). One plausible explanation, not tested here, is aggregation: a listing's
  rating is an average of its own reviews, so a low average can be pulled down as reviews accumulate.
  The association is not evidence that more reviews cause a lower rating.
- **Complete dataset used**: the first supplied `Reviews.csv` copy was truncated (1,048,575 rows) and
  **non-randomly** so (9.2% coverage on high-`listing_id` listings); the complete 5,373,143-row file
  was recovered from the original archive and re-verified before any review analysis was run.
- **Five hypotheses are fully tested** (H1, H2, H3, H4, H5) — the brief requires at least three.

Full numbers: `reports/analytical_report.md`, `outputs/tables/`, and the executed notebook.

## 7. Assumptions & limitations

- No currency column: **within-city analysis only**, no cross-currency price comparison.
- Missing district, host response/acceptance, bedrooms and review scores.
- 160 duplicate `review_id`s investigated and documented, not blindly deleted.
- Reviews are an activity extract — no review text, no sentiment, no bookings/occupancy.
- Unequal city sizes, extreme prices and uneven review activity affect comparisons.
- **Association is not causation.**

### Where everything lives

| Need | File |
|---|---|
| Success criteria & status | `docs/success_criteria.md` |
| Every cleaning decision | `cleaning_log.md` |
| Data-quality assessment | `docs/data_quality_summary.md` |
| Written analytical report | `reports/analytical_report.md` |
| Contribution & collaboration evidence | `docs/contribution_and_collaboration.md` |
| Improvements after feedback | `docs/feedback_and_improvements.md` |
| Brief and project requirements of record | `docs/project_requirements.md` |
| Runnable validation | `scripts/01_validate.py` |

## 8. Deliverables checklist

### Track B deliverables

- [x] Reproducible notebook (runs top-to-bottom, 0 errors) — `notebooks/01_airbnb_trackB.ipynb`
- [x] Data-quality summary — `docs/data_quality_summary.md`
- [x] ≥5 visualisations — **9** in `outputs/figures/`
- [x] Statistical analysis report (9 sections) — `reports/analytical_report.md`
- [x] Research findings and recommendations (7, each evidence-linked)
- [x] Instructions for reproducing the analysis — §5 above + `requirements.txt` / `requirements.lock.txt`

### Final submission

- [x] Code and working files — `scripts/`, `notebooks/`
- [x] README (purpose, tools, setup, methodology, assumptions, limitations)
- [x] Evidence of data inspection, validation and testing — `cleaning_log.md`, `scripts/01_validate.py`, `docs/data_quality_summary.md`
- [x] Evidence of individual contribution and collaboration — `docs/contribution_and_collaboration.md`
- [x] Record of improvements made after feedback — `docs/feedback_and_improvements.md`
- [x] Clear file names and folder structure
- [x] Success criteria (13, with evidence) — `docs/success_criteria.md`


### Data item — resolved

- [x] ~~Complete `Reviews.csv`~~ — **resolved.** The complete 5,373,143-row file was recovered from
      the original archive, re-verified and is used throughout; H3 and the duplicate-review-ID
      investigation are complete. The truncated copy is kept locally in `local_archive/` for the
      audit trail and is not published.

### Final check before submitting

```powershell
.\.venv\Scripts\python.exe scripts\01_validate.py    # 34/34 checks pass
```
