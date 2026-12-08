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
| `Reviews.csv` | 5,373,143 | **1,048,575** | 4 | ❌ **TRUNCATED — re-obtain** |
| `Listings_data_dictionary.csv` | 33 | 33 | 2 | ✅ read and applied |
| `Reviews_data_dictionary.csv` | 4 | 4 | 2 | ✅ read and applied |

> **Filename note:** the brief lists the dictionaries as `Listings_data_dictionary(1).csv` and
> `Reviews_data_dictionary(1).csv`; the supplied files carry the same content without the `(1)`
> suffix. Contents verified identical in structure (Field, Description).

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
| — | *(no field exists)* | There is **no `number_of_reviews` column** → review activity can only come from `Reviews.csv`, which is why the truncation blocks H3 entirely |

### 1.1 Reviews truncation (data-quality flag)
- Actual row count is **1,048,575 = 2²⁰ − 1**, the classic signature of a file split at
  the 1,048,576-line boundary. The supplied extract is only ~19.5% of the expected 5.37M.
- The file is **sorted by `listing_id` ascending** (first data rows ≈ id 11,798; last ≈ id
  30,759,440) and was cut off at the end of that sort order.
- **Selection bias (not just a smaller sample):** because the cut removes the tail of the sort,
  coverage falls as `listing_id` rises — 24.2% of listings with id < 1M appear in the extract,
  22.7% for id 1M–10M, but only **9.2%** for id ≥ 10M, and **123,906 listings are never covered at
  all**. Since `listing_id` broadly increases with listing age, the extract over-represents
  older listings.
- Only **32,737 of 279,712 listings (11.7%)** have any review record in the extract.
- Date range observed within the extract: **2009-06-30 → 2021-02-13**.
- Consequence: any review-count / review-activity metric is **biased and not usable for final
  analysis** until the full file is re-supplied. Listing-level review scores in `Listings.csv`
  are unaffected.
- Action: request the complete `Reviews.csv`; re-run K3–K5 and the review-activity EDA.

---

## 2. Key / relationship checks

| # | Check | Expected | Actual (truncated Reviews) | Decision | Status |
|---|---|---|---|---|---|
| K1 | `Listings.listing_id` unique | 0 duplicates | 279,712 rows / 279,712 distinct → **0 dup** | Keep as PK | ✅ |
| K2 | Every `Reviews.listing_id` exists in Listings | 0 orphans | **0 orphans** | Valid FK | ✅ |
| K3 | Listings with no reviews | count recorded | **246,975** | Recompute on full file | ⚠️ pending |
| K4 | (`listing_id`,`review_id`) unique pair | 0 dup pairs | **0 dup pairs** | Pair is unique | ✅ (partial) |
| K5 | `review_id` duplicates | 160 IDs per brief | **0 in truncation** | Recheck on full file | ⚠️ pending |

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
2. **Reviews file completeness:** the supplied extract is truncated; final review metrics require the full file.
3. **Price = advertised price**, not realised revenue, occupancy or profit.
4. **Association ≠ causation** throughout.
5. Duplicate `review_id` values are investigated, not assumed errors.

---

## 6. Validation evidence

| Check | Method A | Method B | Result | Status |
|---|---|---|---|---|
| Total listings | pandas read | DuckDB `COUNT(*)` | both 279,712 | ✅ |
| Total reviews | pandas/DuckDB | file line count | both 1,048,575 (truncated) | ⚠️ |
| Duplicate review ids | DuckDB `GROUP BY` | (pandas pending full file) | 0 in truncation | ⚠️ |
| Orphan reviews | DuckDB anti-join | — | 0 | ✅ |
