# AnalystLab Africa: Week 1 Airbnb Project (Track B: Data Science)

**Project:** Airbnb Pricing, Location and Listing Characteristics Investigation
**Deadline:** End of Week 1, Thursday 11:59 PM WAT
**Submission:** Official AnalystLab Africa Week 1 Submission Form
**Tools allowed:** Python, pandas, Polars, NumPy, SciPy, Matplotlib, Seaborn, Jupyter, DuckDB/SQL
**Tools banned:** Microsoft Excel

---

## 1. Overview

AnalystLab Africa simulates an accommodation-market analytics engagement using Airbnb data from 10 major cities. As a Track B intern, I use **statistical analysis** to find patterns and relationships in listing prices, room types, location, host attributes and review indicators.

### Datasets
| File | Contents | Size |
|---|---|---|
| Listings.csv | Listings, host info, prices, location, property attributes, review scores | 279,712 rows, 33 columns |
| Reviews.csv | listing_id, review_id, date, reviewer_id | 5,373,143 rows, 4 columns |
| Listings_data_dictionary(1).csv | Field definitions | 33 fields |
| Reviews_data_dictionary(1).csv | Field definitions | 4 fields |

### Key relationships
- `Listings.listing_id` is the primary key.
- `Reviews.listing_id` is the foreign key (one listing to many reviews).
- All review listing IDs exist in Listings, but not every listing has reviews.
- `review_id` has **160 duplicates**; the pair (`listing_id`, `review_id`) is unique.

### Data limitations (must be stated in the report)
- **Currency:** no currency column. Never compare raw prices across cities. Analyse per city, or convert with documented, dated exchange rates.
- **Missing values:** district, host response and acceptance rates, bedrooms, review scores.
- **Duplicate review IDs:** investigate and document; do not blindly delete.
- **No review text:** no sentiment analysis or comment summaries.
- **No bookings or occupancy:** prices are advertised prices, not revenue or profit.
- **Association is not causation.**
- Unequal listing counts across cities, extreme prices and uneven review activity can affect findings.

---

## 2. Required Work

### A. Common tasks (all tracks)
1. **Business problem:** problem, why it matters, intended user, decisions supported, evidence limitations.
2. **Dataset inspection:** files and columns used, record counts, keys, missing values, duplicates, data types, price and currency issues, Listings-Reviews relationship, limitations.
3. **Success criteria:** at least 3 measurable criteria tied to Track B.
4. **Professional standards:** clear file names and folders, documented assumptions, cited tools and sources, evidence of validation, no unnecessary host or reviewer identifiers, reproducible workflow.

### B. Track B tasks

**Task 1: Research questions**
- One primary problem and at least two supporting questions.
- For each: why it matters, variables required, expected outcome, data limitations.

**Task 2: Exploratory data analysis**
1. Inspect datasets
2. Price distributions within each city
3. Room types and property categories
4. Missing values and unusual prices
5. Listing-level review scores
6. Review activity by listing and over time
7. Relationships between variables
8. Visualisations (at least 5)
9. What the results show and what they cannot establish

**Task 3: Hypothesis testing (at least 3)**

For each hypothesis:
- H0 and H1
- Variables
- Statistical test and its assumptions
- Analysis and interpretation
- Statistical vs practical significance
- Limitations

**Task 4: Limitations**

Explain how each of these could affect the findings:
- Missing attributes
- Currency differences
- Unequal city sizes
- Duplicate review IDs
- Different review activity levels
- Missing district data
- Extreme prices
- No booking or occupancy data

Also distinguish association from causation.

**Task 5: Analytical report (9 sections)**
1. Research problem and objectives
2. Dataset inspection and preparation
3. Exploratory data analysis
4. Research questions and hypotheses
5. Statistical methods and assumptions
6. Results and interpretations
7. Visualisations
8. Limitations
9. Recommendations

---

## 3. Deliverables Checklist

**Track B deliverables**
- [ ] Reproducible Python notebook
- [ ] Data-quality summary
- [ ] At least 5 relevant visualisations
- [ ] Statistical analysis report
- [ ] Research findings and recommendations
- [ ] Instructions for reproducing the analysis

**Final submission (everyone)**
- [ ] Code and working files
- [ ] README (purpose, tools, setup, methodology, assumptions, limitations)
- [ ] Evidence of data inspection, validation and testing
- [ ] Evidence of individual contribution and collaboration
- [ ] Record of improvements made after feedback
- [ ] Recorded presentation (5-10 minutes): work, results, limitations, contribution to the overall project
- [ ] Clear file names and folder structure

**Professional development (per the brief)**
- [ ] Update GitHub repo
- [ ] LinkedIn post, tagging AnalystLab Africa
- [ ] X post, tagging @analystlabafric
- [ ] Hashtag #AnalystLabAfrica on both

**Rule:** do not claim integration with other tracks unless I actually used their work.

---

## 4. Proposed Research Design

**Primary question:** How does advertised price vary by room type within individual cities?

**Supporting questions:**
1. Are bedrooms and accommodation capacity associated with advertised price?
2. Is review activity (review count) associated with listing-level review scores?

**Hypotheses and tests**

| # | Hypothesis | Test | Effect size |
|---|---|---|---|
| H1 | Price differs across room types within a city | Kruskal-Wallis, then Dunn's post-hoc | Epsilon-squared |
| H2 | Capacity or bedrooms are associated with price | Spearman correlation | Spearman's rho |
| H3 | Review count is associated with review score | Spearman correlation | Spearman's rho |
| H4 (optional) | Review scores differ across property types | Kruskal-Wallis | Epsilon-squared |

**Why non-parametric:** prices are right-skewed with outliers, so normality assumptions will fail. Check this with histograms, log transforms or a normality test.

**Why effect sizes:** with about 280k rows nearly everything is statistically significant. Report practical significance and say plainly when a result is significant but small.

**Scope control:** do a full walkthrough for 2 or 3 focal cities, then loop the same code over all 10 cities for a summary table.

**Success criteria (examples)**
1. All counts (listings, reviews, duplicates) reconcile with independent checks (DuckDB vs pandas).
2. Every hypothesis states H0/H1, test, assumptions, effect size and interpretation.
3. Notebook runs top to bottom on a fresh environment with no errors.
4. No raw cross-currency price comparisons appear anywhere.

---

## 5. Setup Checklist

```bash
pip install pandas polars duckdb numpy scipy statsmodels scikit-posthocs matplotlib seaborn jupyterlab
```

**Folder structure**
```
airbnb-project/
├── data/
│   ├── raw/          # originals, never edited
│   └── processed/    # cleaned working copies
├── notebooks/
├── sql/ or scripts/
├── outputs/          # charts and figures
├── cleaning_log.md   # every cleaning decision
└── README.md
```

- [ ] Python 3.10+ and Jupyter working
- [ ] Libraries installed
- [ ] Folder structure created
- [ ] GitHub repo initialised, raw data excluded via .gitignore
- [ ] All 4 files in `data/raw/`
- [ ] Screen recorder ready (OBS, Zoom or Loom)
- [ ] `cleaning_log.md` started

---

## 6. Two-Day Plan

### Day 1: Foundation and exploration
- [ ] Set up environment, folders and repo
- [ ] Read both data dictionaries
- [ ] Load Listings (pandas); load Reviews (DuckDB or Polars)
- [ ] Check `listing_id` uniqueness
- [ ] Validate Listings-Reviews relationship and count listings with no reviews
- [ ] Investigate the 160 duplicate `review_id` values and document the treatment
- [ ] Profile missing values per column
- [ ] Inspect data types; clean the price field (symbols, text to numeric)
- [ ] Flag zero, negative and extreme prices; document the decision
- [ ] Write business problem, dataset inspection and success criteria
- [ ] Finalise research questions and hypotheses
- [ ] Start EDA (price distributions per city, room and property types)

### Day 2 morning: Analysis
- [ ] Finish EDA (review scores, review activity over time, relationships)
- [ ] Run H1 to H3 (and H4 if time allows) with assumption checks
- [ ] Compute effect sizes
- [ ] Produce at least 5 visualisations
- [ ] Independently verify key numbers

### Day 2 afternoon: Packaging
- [ ] Write the analytical report (9 sections) and limitations
- [ ] Write recommendations
- [ ] Write README and reproduction instructions
- [ ] Re-run the notebook top to bottom to confirm it reproduces
- [ ] Record the 5-10 minute presentation
- [ ] Post on GitHub, LinkedIn and X
- [ ] **Submit well before Thursday 11:59 PM WAT**

---

## 7. Cleaning Log Template

| # | Issue found | Where | Count affected | Decision | Reason |
|---|---|---|---|---|---|
| 1 | Duplicate review_id | Reviews | 160 | (decide) | (reason) |
| 2 | Missing bedrooms | Listings | (n) | (decide) | (reason) |
| 3 | Non-positive prices | Listings | (n) | (decide) | (reason) |
| 4 | Extreme prices | Listings | (n) | (decide) | (reason) |

---

## 8. Do and Don't

**Do**
- Analyse prices within each city and state the currency context
- Preserve raw files; work on copies
- Document every assumption and cleaning decision
- Say what the results cannot establish

**Don't**
- Use Excel
- Compare raw prices across cities
- Present prices as revenue, or review counts as satisfaction
- Claim causation from correlation
- Delete duplicates without investigating
- Expose host or reviewer identifiers unnecessarily