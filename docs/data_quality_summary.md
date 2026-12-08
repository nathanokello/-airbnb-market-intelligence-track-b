# Data-Quality Summary

**Project:** Airbnb Pricing, Location & Listing Characteristics (Track B — Data Science)
**Analyst:** AnalystLab Africa Week 1 · Batch G
**Inspection date:** 2026-12-07
**Tools:** pandas 3.1.2, DuckDB 2.0.1 (Reviews handled out-of-core)

---

## 1. Source inventory

| File | Expected rows | Actual rows | Cols | Verdict |
|---|---:|---:|---:|---|
| `Listings.csv` | 279,712 | **279,712** | 33 | ✅ matches brief |
| `Reviews.csv` | 5,373,143 | **1,048,575** | 4 | ❌ **truncated (~19.5%)** |
| `Listings_data_dictionary.csv` | 33 | 33 | 2 | ✅ |
| `Reviews_data_dictionary.csv` | 4 | 4 | 2 | ✅ |

### Reviews truncation
`1,048,575 = 2²⁰ − 1` — the exact signature of a file split at the 1,048,576-line boundary.
Dates run 2009-06-30 → 2021-02-13. The file is **sorted by `listing_id` ascending** and was cut off
at the end of that sort, which creates a **selection bias**, not merely a smaller sample:

| `listing_id` band | Listings | With reviews in extract | Coverage |
|---|---:|---:|---:|
| < 1M | 6,291 | 1,523 | 24.2% |
| 1M – 10M | 44,478 | 10,090 | 22.7% |
| ≥ 10M | 228,943 | 21,124 | **9.2%** |

Only **32,737 of 279,712 listings (11.7%)** have any review record, and **123,906 listings are never
covered**. Because `listing_id` broadly increases with listing age, the extract over-represents
older listings. **Any review-count metric on this extract is biased**; review analysis is deferred
until the complete 5.37M-row file is supplied. Listing-level review scores (`review_scores_*`) come
from `Listings.csv` and are unaffected.

---

## 2. Structural checks

| Check | Method | Result | Status |
|---|---|---|---|
| `listing_id` unique | pandas `is_unique` | True (279,712 distinct) | ✅ |
| Listings count | pandas vs DuckDB `COUNT(*)` | 279,712 = 279,712 | ✅ |
| Reviews count | DuckDB vs file line count | 1,048,575 = 1,048,575 | ✅ (but truncated) |
| Orphan reviews | DuckDB anti-join | 0 | ✅ |
| (`listing_id`,`review_id`) unique | DuckDB | 0 duplicate pairs | ✅ (partial extract) |
| Duplicate `review_id` | DuckDB `GROUP BY` | 0 in extract; brief reports 160 in full file | ⚠️ pending |

---

## 3. Missing values (`Listings.csv`)

| Column | Nulls | % missing | Treatment |
|---|---:|---:|---|
| `district` | 242,700 | 86.8% | Excluded from analysis; not imputed |
| `host_response_time` / `host_response_rate` | 128,782 | 46.0% | Not used in tests; reported |
| `host_acceptance_rate` | 113,087 | 40.4% | Not used in tests; reported |
| `review_scores_*` sub-scores | ~91,700 | 32.8% | Pairwise deletion in score analysis |
| `review_scores_rating` | 91,405 | 32.7% | Pairwise deletion; n reported |
| `bedrooms` | 29,435 | 10.5% | Pairwise deletion in bedroom tests |
| `host_location` | 840 | 0.3% | Not material |
| `name`, `host_since`, superhost flags | 165–175 | 0.1% | Not material |

No missing values in `price`, `city`, `room_type`, `property_type`, `accommodates`,
`latitude`, `longitude`.

---

## 4. Price validity

| Issue | Count | Decision |
|---|---:|---|
| Non-positive prices (0) | 113 | Excluded from price statistics |
| Negative prices | 0 | — |
| Prices > 10,000 | 1,284 | **Not** deleted; per-city `Q3 + 3·IQR` flag used |
| Flagged far-out extremes | see `outputs/tables/h2_spearman.csv` + notebook | Retained; sensitivity test re-runs without them |

`price` is stored as an **integer** in local currency; no symbols, commas or text to parse.

---

## 5. Currency

No currency column exists. Ranges confirm each city uses local currency (median advertised price:
Bangkok 1,100 THB; Cape Town 1,069 ZAR; Mexico City 664 MXN; Hong Kong 386 HKD; Rio 280 BRL;
Istanbul 252 TRY; Sydney 120 AUD; New York 99 USD; Paris 80 EUR; Rome 65 EUR). **All price analysis
is within-city. No raw cross-currency comparison is made.**

---

## 6. Analytical sample

| Step | Rows |
|---|---:|
| Listings loaded | 279,712 |
| After removing non-positive prices | **279,599** |
| Listings flagged as far-out extreme (kept, sensitivity only) | — see notebook |
| Cities | 10 |
| Room types | 4 |
| Property types | 144 |

---

## 7. Validation evidence

- Listing counts reconciled between pandas and DuckDB (279,712).
- Review counts reconciled between DuckDB and file line count (1,048,575).
- Referential integrity verified with an anti-join (0 orphan reviews).
- Extreme-price sensitivity check re-runs H1/H2 with flagged rows removed; effect sizes and
  Spearman correlations are materially unchanged (see `outputs/tables/sensitivity_extremes.csv`).

---

## 8. Open items before submission

1. **Obtain the full `Reviews.csv` (5,373,143 rows)** and re-run the review-activity cells.
2. Confirm the **160 duplicate `review_id`** values and document treatment (investigate, do not
   blindly delete — the `(listing_id, review_id)` pair is the unique key).
3. Recompute listings-with-no-reviews and review-count/scores hypothesis (H3) on the full file.
