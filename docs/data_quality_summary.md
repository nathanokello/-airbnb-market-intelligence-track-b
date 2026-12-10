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
| `Reviews.csv` | 5,373,143 | **5,373,143** | 4 | ✅ complete (see below) |
| `Listings_data_dictionary.csv` | 33 | 33 | 2 | ✅ |
| `Reviews_data_dictionary.csv` | 4 | 4 | 2 | ✅ |

### Reviews truncation — found, diagnosed and resolved

The first copy of `Reviews.csv` supplied to the project contained **1,048,575 rows (= 2²⁰ − 1)**,
the exact signature of a file cut at the 1,048,576-line boundary. It was **sorted by `listing_id`
ascending** and cut at the end of that sort, so the loss was **systematic, not random**:

| `listing_id` band | Listings | Coverage in the truncated copy | Coverage in the complete file |
|---|---:|---:|---:|
| < 1M | 6,291 | 24.2% | 90.0% |
| 1M – 10M | 44,478 | 22.7% | 78.3% |
| ≥ 10M | 228,943 | **9.2%** | 66.9% |

Only 32,737 of 279,712 listings (11.7%) had any review record, and 123,906 listings were never
covered — the extract over-represented older listings, so review-activity conclusions would have
been biased.

**Resolution:** the complete file was recovered from the original `Airbnb+Data` archive and
re-verified from its installed path — 5,373,143 rows, 5,372,983 distinct `review_id` values,
160 duplicated `review_id` values (320 rows) with **0** duplicated `(listing_id, review_id)` pairs,
**0** orphan reviews, dates 2008-11-16 → 2021-03-01. The truncated copy is retained locally in
`local_archive/` for the audit trail and is not used for analysis or published.

---

## 2. Structural checks

| Check | Method | Result | Status |
|---|---|---|---|
| `listing_id` unique | pandas `is_unique` | True (279,712 distinct) | ✅ |
| Listings count | pandas vs DuckDB `COUNT(*)` | 279,712 = 279,712 | ✅ |
| Reviews count | DuckDB vs file line count | 5,373,143 = 5,373,143 | ✅ |
| Orphan reviews | DuckDB anti-join | 0 | ✅ |
| (`listing_id`,`review_id`) unique | DuckDB | 0 duplicate pairs | ✅ |
| Duplicate `review_id` | DuckDB `GROUP BY` | 160 ids / 320 rows — each repeated id on a **different listing**; genuine distinct reviews, not duplicate records. **All rows retained, none deleted** | ✅ |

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

**Text encoding.** Some free-text fields in the source file (e.g. the listing `name`) contain
mojibake such as `mÃ‚Â²`. This does not affect the numeric analysis, because no free-text field is
used in any statistical test — only `city`, `room_type`, `property_type` and numeric columns enter
the models.

---

## 4. Price validity

| Issue | Count | Decision |
|---|---:|---|
| Non-positive prices (0) | 113 | Excluded from price statistics |
| Negative prices | 0 | — |
| Prices > 10,000 | 1,284 | **Not** deleted; per-city `Q3 + 3·IQR` flag used |
| Flagged far-out extremes | see `outputs/tables/sensitivity_extremes.csv` + notebook | Retained; sensitivity test re-runs H1/H2 without them in all 10 cities |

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
- Review counts reconciled between DuckDB and file line count (5,373,143).
- Referential integrity verified with an anti-join (0 orphan reviews).
- Extreme-price sensitivity check re-runs H1/H2 with flagged rows removed in **all 10 cities**;
  no result changes direction or loses significance, though three effect-size bands move at the
  margin (see `outputs/tables/sensitivity_extremes.csv`).

---

## 8. Review activity — complete extract

| Metric | Value |
|---|---|
| Review rows | 5,373,143 |
| Date range | 2008-11-16 → 2021-03-01 |
| Peak month | October 2019 (168,432 reviews) |
| Listings with ≥1 review | 193,556 of 279,712 (69.2%) |
| Listings with no reviews | 86,156 (30.8%) |
| Mean reviews per reviewed listing | 27.8 |
| Median | 9 |
| Maximum | 1,434 |

## 9. Status

All items previously open are now closed:

1. ✅ **Complete `Reviews.csv` (5,373,143 rows)** installed and verified — review-activity analysis
   and H3 executed on the full extract.
2. ✅ **The 160 duplicate `review_id` values** investigated: each repeated id sits on a *different*
   listing and the `(listing_id, review_id)` pair is unique, so they are genuine distinct reviews
   sharing an identifier. All rows retained; none deleted; treatment documented.
3. ✅ Listings-with-no-reviews and the review-activity/score hypothesis recomputed on the full file.
