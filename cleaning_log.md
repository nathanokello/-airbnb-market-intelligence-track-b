# Cleaning & Decision Log

Airbnb Market Intelligence — Track B (Data Science)
Dataset: AnalystLab Africa Week 1 · Listings / Reviews (10 cities)
Rule: raw files are never modified. All work happens on copies in `data/processed/`.

## Status legend
`TODO` = not yet investigated · `DECIDED` = decision recorded · `VERIFIED` = independently confirmed.

---

## 1. Source inventory (verified 2026-12-07)

| File | Rows (expected) | Rows (actual) | Cols | Status |
|---|---|---|---|---|
| `Listings.csv` | 279,712 | **279,712** | 33 | ✅ matches brief |
| `Reviews.csv` | 5,373,143 | **5,373,143** | 4 | ✅ complete (see §1.1) |
| `Listings_data_dictionary.csv` | 33 | 33 | 2 | ✅ read and applied |
| `Reviews_data_dictionary.csv` | 4 | 4 | 2 | ✅ read and applied |

> **Filename note:** the brief lists the dictionaries as `Listings_data_dictionary(1).csv` and
> `Reviews_data_dictionary(1).csv`; the supplied files carry the same content without the `(1)`
> suffix. Contents verified identical in structure (Field, Description).

### 1.1 Reviews truncation — found, diagnosed and resolved

| Stage | Rows | Status |
|---|---:|---|
| First copy supplied to the project | 1,048,575 | ❌ truncated at 2²⁰ − 1 lines |
| Complete file recovered from the original uploaded archive | **5,373,143** | ✅ verified and installed |

- The first copy was **sorted by `listing_id` ascending** and cut at the end of that sort, so the
  loss was **systematic, not random**: coverage fell from 24.2% of listings with id < 1M, to 22.7%
  for 1M–10M, to only **9.2%** for id ≥ 10M, and 123,906 listings were never covered at all.
  A random 19.5% sample would have given ~24% coverage in every band.
- **Why it mattered:** on that extract only 32,737 of 279,712 listings (11.7%) had any review
  record, and review-activity conclusions would have been biased toward older listings.
- **Resolution:** the complete file was recovered from the original `Airbnb+Data` archive and
  re-verified from its installed path — 5,373,143 rows, 5,372,983 distinct `review_id` values,
  160 duplicated `review_id` values, 0 duplicated `(listing_id, review_id)` pairs, 0 orphan
  reviews, dates 2008-11-16 → 2021-03-01. Coverage is now 90.0% / 78.3% / 66.9% across the
  `listing_id` bands — consistent with listings that genuinely have no reviews.
- **Decision:** the truncated copy is retained locally in `local_archive/` for the audit trail and
  is **not** used for any analysis or published to the repository.

### 1.0 What the data dictionaries confirm

| Field | Dictionary definition | Effect on the analysis |
|---|---|---|
| `price` | "Listing price (in each country's currency)" | **Confirms** local-currency pricing → within-city analysis only, no FX conversion |
| `review_scores_rating` | "Listing's overall rating (out of 100)" | H4 tests the 0–100 overall rating (not the 0–10 sub-scores) |
| `review_scores_*` (6 sub-scores) | "... (out of 10)" | Different scale — never pooled with the overall rating |
| `host_response_rate` | "Percentage of times the Host responds" | Stored as a **proportion in [0,1]** (values 0, 0.5, 0.67, 1.0), not 0–100 — rank tests are unaffected, but the report must not describe these as "0–100%" |
| `host_acceptance_rate` | "Percentage of times the Host accepts a booking request" | Same proportion encoding |
| `amenities` | "Amenities the Listing includes" | JSON-style string array — usable as a feature, not used in the current hypotheses |
| `host_since` | "Date the Host joined Airbnb" | String date, not datetime; not used in current tests |
| `district` | "District the Listing is in" | Only **5 distinct values** and 86.8% missing → not a usable analytical field |
| — | *(no field exists)* | There is **no `number_of_reviews` column** → review activity can only come from `Reviews.csv`, so the complete file is essential for H3 |

---

## 2. Key / relationship checks

| # | Check | Expected | Actual (complete Reviews) | Decision | Status |
|---|---|---|---|---|---|
| K1 | `Listings.listing_id` unique | 0 duplicates | 279,712 rows / 279,712 distinct → **0 dup** | Keep as PK | ✅ |
| K2 | Every `Reviews.listing_id` exists in Listings | 0 orphans | **0 orphans** | Valid FK | ✅ |
| K3 | Listings with no reviews | count recorded | **86,156 (30.8%)**; 193,556 listings have ≥1 review | Report as a coverage fact | ✅ |
| K4 | (`listing_id`,`review_id`) unique pair | 0 dup pairs | **0 dup pairs** | Pair is the unique key | ✅ |
| K5 | `review_id` duplicates | 160 IDs per brief | **160 IDs (320 rows)** — each repeated id sits on a **different listing**; 0 duplicate pairs | **Retain all rows, flag only.** Not duplicated records of one review, so deleting them would remove genuine reviews | ✅ |

### 2.1 Duplicate `review_id` investigation (not deleted)
- 160 `review_id` values appear twice (320 rows); every repeated id appears on **two different
  listings**, and the `(listing_id, review_id)` pair is unique across all 5,373,143 rows.
- Interpretation: these are distinct reviews that share an identifier (identifier reuse upstream),
  **not** duplicate copies of the same review.
- **Treatment:** all rows retained; counts are computed on the unique `(listing_id, review_id)`
  pair. No record was deleted. Documented in `outputs/tables/duplicate_review_ids.csv`.

---

## 3. Profiled column health (Listings, n = 279,712)

| Column | Nulls | Note |
|---|---|---|
| `district` | 242,700 (86.8%) | Too sparse for district-level analysis |
| `host_response_time` / `host_response_rate` | 128,782 (46.0%) | Cannot impute without bias |
| `host_acceptance_rate` | 113,087 (40.4%) | Same |
| `review_scores_rating` | 91,405 (32.7%) | Exclude pairwise, report n |
| `review_scores_*` sub-scores | ~91,700 (32.8%) | Exclude pairwise |
| `bedrooms` | 29,435 (10.5%) | Retain for non-bedroom analysis |
| `name` / `host_since` / superhost flags | 165–175 | Negligible |

### 3.1 Price field
- `price` is already **integer**, no currency symbols or thousands separators → **no parsing
  needed** (contrary to the anticipated text-clean step).
- **113 non-positive** values (0; need to check for negatives) and **1,284 values > 10,000**.
- Prices are in **local currency per city**; ranges confirm this (median: Bangkok 1,100 THB,
  Cape Town 1,069 ZAR, Mexico City 661 MXN, Hong Kong 386 HKD, Rio 280 BRL, Istanbul 252 TRY,
  Sydney 120 AUD, New York 99 USD, Paris 80 EUR, Rome 65 EUR).
- **Decision:** within-city analysis only; exclude non-positive prices from price statistics;
  flag extremes by per-city IQR (not a global cutoff) and report robustness.

---

## 4. City / market profile

| City | Listings | Currency (inferred) | Median price |
|---|---|---|---|
| Paris | 64,690 | EUR | 80 |
| New York | 37,012 | USD | 99 |
| Sydney | 33,630 | AUD | 120 |
| Rome | 27,647 | EUR | 65 |
| Rio de Janeiro | 26,615 | BRL | 280 |
| Istanbul | 24,519 | TRY | 252 |
| Mexico City | 20,065 | MXN | 661 |
| Bangkok | 19,361 | THB | 1,100 |
| Cape Town | 19,086 | ZAR | 1,069 |
| Hong Kong | 7,087 | HKD | 386 |

- Room types: Entire place 182,005 · Private room 86,988 · Hotel room 5,857 · Shared room 4,862.
- 144 distinct `property_type` values; top: Entire apartment 138,989.

---

## 5. Assumptions

1. **Currency:** prices are in local city currency; no FX conversion. All price analysis is **within-city only**.
2. **Reviews file completeness:** the complete 5,373,143-row file is in use (the first copy supplied was
   truncated; see §1.1). Review metrics are computed on the unique `(listing_id, review_id)` pair.
3. **Price = advertised price**, not realised revenue, occupancy or profit.
4. **Association ≠ causation** throughout.
5. Duplicate `review_id` values are investigated, not assumed errors — all rows retained (§2.1).
6. **Rating/review aggregation:** a listing's rating is an aggregate of its reviews, so aggregation
   is a plausible (untested) contributor to the review-count ↔ rating relationship; how much it
   explains was not measured and the relationship is not read as causal.

---

## 6. Validation evidence

| Check | Method A | Method B | Result | Status |
|---|---|---|---|---|
| Total listings | pandas read | DuckDB `COUNT(*)` | both 279,712 | ✅ |
| Total reviews | DuckDB `COUNT(*)` | file line count | both 5,373,143 (matches brief) | ✅ |
| Duplicate review ids | DuckDB `GROUP BY` | `COUNT(DISTINCT review_id)` = 5,372,983 | 160 duplicated ids / 320 rows | ✅ |
| Duplicate pairs | DuckDB `GROUP BY listing_id, review_id` | — | 0 | ✅ |
| Orphan reviews | DuckDB anti-join | pandas merge check | 0 | ✅ |
