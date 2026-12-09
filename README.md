# Airbnb Market Intelligence — Pricing, Location & Listing Characteristics

**Programme:** AnalystLab Africa Experience Lab — Week 1
**Track:** B — Data Science
**Deadline:** Thursday, 11:59 PM WAT
**Author:** Nathan Okello · **Repo:** https://github.com/nathanokello/-airbnb-market-intelligence-track-b

Statistical investigation of how advertised Airbnb prices vary by room type, capacity and
review activity across 10 major cities — using listings and historical review records.

| Link | What it is |
|---|---|
| [Repository](https://github.com/nathanokello/-airbnb-market-intelligence-track-b) | This project — code, notebook, figures, report |
| [Executed notebook (HTML)](reports/01_airbnb_trackB.html) | The full analysis with outputs, open in any browser |
| [Analytical report](reports/analytical_report.md) | 9-section written report |
| [Data-quality summary](docs/data_quality_summary.md) | Integrity checks, missingness, price validity |
| [Success criteria](docs/success_criteria.md) | 12 measurable criteria with evidence and status |
| [Slide deck](presentation/slides.html) | Ready-to-present 9-slide deck (arrows to navigate, `N` for speaker notes) |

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
- **Deferred:** Is review activity associated with review scores? (requires the complete Reviews file)

Hypotheses (H0/H1), tests and effect sizes are documented in the notebook and report.

## 3. Tools

Python 3.14 · pandas · NumPy · SciPy · DuckDB · Matplotlib · Seaborn · statsmodels ·
scikit-posthocs · Jupyter. **Microsoft Excel is not used.**

## 4. Project structure

```
AIR BNB  PROJECT/
├── data/
│   ├── raw/            # original CSVs — never edited
│   └── processed/      # cleaned working copies (parquet)
├── notebooks/          # reproducible analysis notebook
├── scripts/            # cleaning + shared helpers
├── outputs/
│   ├── figures/        # exported charts (300 dpi)
│   └── tables/         # exported result tables
├── reports/            # analytical report
├── presentation/       # 5–10 min presentation outline
├── docs/               # data-quality summary
├── cleaning_log.md     # every cleaning decision
├── requirements.txt
└── README.md
```

## 5. Setup & reproduction

```powershell
# 1. Create / activate environment (already created)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 3. Place the four raw files in data/raw/
#    Listings.csv, Reviews.csv,
#    Listings_data_dictionary(1).csv, Reviews_data_dictionary(1).csv

# 4. Run the notebook top to bottom (headless, reproducible)
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace ^
  notebooks\01_airbnb_trackB.ipynb --ExecutePreprocessor.timeout=600

# 5. Or open the interactive copy
.\.venv\Scripts\jupyter-lab notebooks/
```

A pre-rendered HTML copy is at `reports/01_airbnb_trackB.html`.

## 6. Methodology (summary)

1. **Audit** — schemas, uniqueness, join integrity, duplicate review ids, missing values.
2. **Clean** — parse prices, flag invalid/extreme values, document every decision.
3. **EDA** — per-city price distributions, room/property mix, review scores and activity.
4. **Test** — Kruskal–Wallis + Dunn (room type → price), Spearman (capacity ↔ price,
   review count ↔ score), with assumption checks and effect sizes.
5. **Report** — 9-section analytical report, limitations, recommendations.

### Key findings (Listings-side analysis — complete)

- **Room type separates price in all 10 cities** (Kruskal–Wallis, p < 0.001). Practical effect size
  ranges from small (Bangkok ε²=0.05) and medium (Paris ε²=0.08) to large (New York 0.41, Sydney 0.43).
- **Capacity is a consistent pricing anchor**: Spearman ρ for `accommodates` 0.31–0.68 and for
  `bedrooms` 0.37–0.67 across cities.
- **Room-type ordering is market-specific** — Cape Town and Bangkok do not follow the Paris/New York
  pattern, so city-level generalisations are unsafe.
- **Ratings barely differ by room type**: significant in all 10 cities, but ε² ≤ 0.02 — about one
  rating point in practice. A textbook "statistically significant, practically negligible" result.
- **Host response rate is weakly linked to ratings** (ρ 0.03–0.17, consistent direction);
  **host acceptance rate shows no measurable relationship** (null finding, ρ −0.07 to +0.08).
- **Robust to extremes**: removing per-city `Q3 + 3·IQR` outliers leaves conclusions unchanged.
- **Review-activity tests (H3) are deferred** because the supplied `Reviews.csv` is truncated to
  1,048,575 of 5,373,143 rows (~19.5%). Reporting on it would be biased.
- **Four hypotheses are fully tested** (H1, H2, H4, H5) — the brief requires at least three.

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
| Presentation script | `presentation/outline.md` |
| LinkedIn / X drafts | `docs/social_posts.md` |
| Runnable validation | `scripts/01_validate.py` |

## 8. Deliverables checklist

### Track B deliverables

- [x] Reproducible notebook (runs top-to-bottom, 0 errors) — `notebooks/01_airbnb_trackB.ipynb`
- [x] Data-quality summary — `docs/data_quality_summary.md`
- [x] ≥5 visualisations — **9** in `outputs/figures/`
- [x] Statistical analysis report (9 sections) — `reports/analytical_report.md`
- [x] Research findings and recommendations (7, each evidence-linked)
- [x] Instructions for reproducing the analysis — §5 above + `requirements.txt`

### Final submission

- [x] Code and working files — `scripts/`, `notebooks/`
- [x] README (purpose, tools, setup, methodology, assumptions, limitations)
- [x] Evidence of data inspection, validation and testing — `cleaning_log.md`, `scripts/01_validate.py`, `docs/data_quality_summary.md`
- [x] Evidence of individual contribution and collaboration — `docs/contribution_and_collaboration.md`
- [x] Record of improvements made after feedback — `docs/feedback_and_improvements.md`
- [ ] Recorded presentation (5–10 min) — deck at `presentation/slides.html`, script at `presentation/outline.md` **(your action)**
- [x] Clear file names and folder structure
- [x] Success criteria (12, with evidence) — `docs/success_criteria.md`

### Professional development

- [ ] GitHub repo updated — local repo ready, remote not yet created **(your action)**
- [ ] LinkedIn post tagging AnalystLab Africa — draft at `docs/social_posts.md` **(your action)**
- [ ] X post tagging @analystlabafric — draft at `docs/social_posts.md` **(your action)**
- [x] #AnalystLabAfrica included in both drafts

### Open data item

- [ ] **Complete `Reviews.csv` (5,373,143 rows)** — closes H3 and the duplicate-review-ID check.
      The notebook detects completeness automatically and runs the deferred cells on its own.

### Final check before submitting

```powershell
.\.venv\Scripts\python.exe scripts\01_validate.py    # 31/32 pass; 1 expected failure = Reviews gap
```
