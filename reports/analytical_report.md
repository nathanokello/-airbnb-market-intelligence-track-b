# Airbnb Pricing, Location & Listing Characteristics
## Statistical Analysis Report — Track B (Data Science)

**Programme:** AnalystLab Africa Experience Lab · Week 1 · Batch G
**Author:** _[Your name]_
**Date:** 2026-12-07
**Data:** Airbnb Listings (279,712 records) and Reviews (truncated extract: 1,048,575 of 5,373,143 records)
**Tools:** Python 3.14, pandas, NumPy, SciPy, DuckDB, Matplotlib, Seaborn, statsmodels, scikit-posthocs

---

## 1. Research problem and objectives

**Primary problem.** Accommodation-market stakeholders cannot tell, from raw listing counts or a
single average price, how the *type* of accommodation relates to what hosts advertise. Because each
city prices in its own currency, headline price comparisons are misleading. The problem is therefore
to establish whether advertised price differs systematically by room type **within** a city, and
which measurable listing characteristics move with price.

**Objectives.**
1. Describe listing supply, room/property mix and price distributions per city.
2. Test whether advertised price differs across room types within each city.
3. Quantify the association between capacity/bedrooms and advertised price.
4. Assess whether review activity is associated with listing-level review scores.
5. Report statistical *and* practical significance, with explicit limitations.

**Intended users.** Market analysts, prospective hosts and platform strategy teams evaluating one
city at a time.

**Decisions supported.** Choosing which room type to list, judging whether a listing's capacity
justifies its price position, and prioritising cities for deeper market study.

**Evidence constraints.** Advertised prices only — not bookings, occupancy or revenue; no currency
field; no review text; association is not causation.

---

## 2. Dataset inspection and preparation

| File | Rows | Columns | Use |
|---|---:|---:|---|
| `Listings.csv` | 279,712 | 33 | Listing, host, price, location, scores |
| `Reviews.csv` | **1,048,575** (expected 5,373,143) | 4 | Review activity — **truncated** |
| `Listings_data_dictionary.csv` | 33 | 2 | Field definitions |
| `Reviews_data_dictionary.csv` | 4 | 2 | Field definitions |

**Key integrity results.** `listing_id` is a clean primary key (0 duplicates). Every
`Reviews.listing_id` matches a listing (0 orphans). `(listing_id, review_id)` is unique in the
supplied extract. The 160 duplicate `review_id` values reported in the brief cannot be confirmed on
the truncated extract and are therefore left for re-checking rather than deleted.

**Preparation decisions (full detail in `cleaning_log.md`).**
- `price` is already an integer in local currency — no text parsing required.
- 113 non-positive prices removed; 279,599 listings retained.
- Far-out extremes flagged per city at `Q3 + 3·IQR` (not deleted); sensitivity check re-runs tests
  without them.
- Missing values are **not imputed**: `district` 86.8%, host response 46.0%, review scores 32.7%,
  `bedrooms` 10.5%. Each test reports its own pairwise n.
- All price analysis is **within-city**; no raw cross-currency comparison is made.

**Critical data-quality flag.** `Reviews.csv` contains exactly 1,048,575 rows (2²⁰ − 1), i.e. only
~19.5% of the expected records — a truncation artefact. Review-activity results are provisional;
H3 is deferred until the full file is available.

---

## 3. Exploratory data analysis

**Supply.** Paris is the largest market (64,628 usable listings), followed by New York (36,984) and
Sydney (33,630); Hong Kong is smallest (7,087). Unequal sizes matter for test power.

**Room type.** Entire place dominates (182,005), then private room (86,988), hotel room (5,857) and
shared room (4,862). There are 144 property types, led by "Entire apartment" (138,989); the long tail
requires grouping before any test.

| City | Listings | Currency | Median | Q1 | Q3 | P95 |
|---|---:|---|---:|---:|---:|---:|
| Paris | 64,628 | EUR | 80 | 59 | 120 | 270 |
| New York | 36,984 | USD | 99 | 60 | 151 | 349 |
| Sydney | 33,630 | AUD | 120 | 74 | 219 | 700 |
| Rome | 27,641 | EUR | 65 | 45 | 99 | 240 |
| Rio de Janeiro | 26,608 | BRL | 280 | 157 | 550 | 1,957 |
| Istanbul | 24,517 | TRY | 252 | 150 | 449 | 1,185 |
| Mexico City | 20,058 | MXN | 664 | 392 | 1,124 | 2,861 |
| Bangkok | 19,360 | THB | 1,100 | 700 | 1,900 | 5,287 |
| Cape Town | 19,086 | ZAR | 1,069 | 650 | 2,200 | 7,868 |
| Hong Kong | 7,087 | HKD | 386 | 248 | 700 | 1,938 |

The currency differences are visible in the ranges themselves: comparing these medians directly
would be invalid.

**Review scores.** 67.3% of listings carry a rating; the distribution is strongly left-skewed toward
100. Missing scores are not random (newer or inactive listings are less likely to be rated), so score
findings describe *rated listings only*.

---

## 4. Research questions and hypotheses

| # | Question | H₀ | H₁ | Test | Effect size |
|---|---|---|---|---|---|
| Primary | Does price differ by room type within a city? | All room types share one price distribution | At least one differs | Kruskal–Wallis + Dunn | ε² |
| Supporting 1 | Are bedrooms/capacity associated with price? | No monotonic association | Association exists | Spearman ρ | ρ |
| Supporting 2 | Is review activity associated with review score? | No monotonic association | Association exists | Spearman ρ | ρ |

**Why these variables.** `price` is the outcome; `room_type`, `accommodates` and `bedrooms` are
listing characteristics available at listing time; `review_scores_rating` and review count describe
the guest-experience side.

**Expected outcome.** Price should rise from shared → private → entire place, and with capacity, but
the strength should vary by market. Review count and score are expected to be weakly related.

---

## 5. Statistical methods and assumptions

**Kruskal–Wallis** — non-parametric one-way test of equal distributions. Used because advertised
prices are right-skewed with extreme values, so normality and equal-variance assumptions for ANOVA
fail. Assumptions: independent observations, comparable distribution shape. When significant,
**Dunn's post-hoc** with Bonferroni adjustment locates the differing pairs.

**Effect size ε²** = (H − k + 1)/(n − k). Conventional reading: 0.01 small, 0.06 medium, 0.14 large.

**Spearman ρ** — rank correlation, robust to skew and outliers; assumes a monotonic (not necessarily
linear) relationship. |ρ| ≈ 0.1 small, 0.3 moderate, 0.5 strong.

**Why effect sizes matter.** With samples of 7,000–65,000, p-values are almost always below any
threshold. A tiny p-value beside a small ε² or ρ means the difference exists but is practically
minor. Every result below is reported with its effect size.

**Multiple testing.** Dunn's pairwise comparisons are Bonferroni-corrected
(α = 0.05 / number of pairs).

---

## 6. Results and interpretations

### H1 — Price differs across room types within a city

All ten cities reject H₀ (p < 0.001). Practical size varies substantially:

| City | n | H | ε² | Practical size | Median: entire / private / hotel / shared |
|---|---:|---:|---:|---|---|
| Sydney | 33,630 | 14,359.6 | 0.427 | large | 176 / 68 / 149 / 39 (AUD) |
| New York | 36,984 | 15,303.2 | 0.414 | large | 140 / 60 / 163 / 45 (USD) |
| Mexico City | 20,058 | 6,586.4 | 0.328 | large | 950 / 400 / 1,301 / 300 (MXN) |
| Hong Kong | 7,087 | 1,889.3 | 0.266 | large | 690 / 300 / 450 / 186 (HKD) |
| Istanbul | 24,517 | 5,308.3 | 0.216 | large | 350 / 163 / 325 / 100 (TRY) |
| Rome | 27,641 | 4,243.5 | 0.153 | large | 77 / 49 / 60 / 20 (EUR) |
| Rio de Janeiro | 26,608 | 4,062.9 | 0.153 | large | 350 / 160 / 194 / 100 (BRL) |
| Cape Town | 19,086 | 2,689.3 | 0.141 | large | 1,288 / 622 / 1,350 / 282 (ZAR) |
| Paris | 64,628 | 5,339.0 | 0.083 | medium | 82 / 53 / 162 / 34 (EUR) |
| Bangkok | 19,360 | 933.0 | 0.048 | small | 1,192 / 1,000 / 1,275 / 450 (THB) |

**Interpretation.** Room type matters everywhere, but the ordering is *not* uniform. In Paris,
Sydney and New York, entire places are clearly the premium option; in Cape Town and Bangkok, private
rooms sit much closer to entire places, and hotel rooms can price above entire places. That is a
market-structure finding, not a universal rule.

Dunn's test in the focal cities shows **all six room-type pairs differ in Paris and New York**;
in **Cape Town five of six differ**, with hotel room and entire place statistically
indistinguishable after correction.

### H2 — Capacity and bedrooms are associated with price

Spearman ρ is positive and significant in every city for both variables:

| Variable | Range of ρ | Weakest | Strongest |
|---|---|---|---|
| `accommodates` | 0.31 – 0.68 | Bangkok (0.31) | Sydney (0.68) |
| `bedrooms` | 0.37 – 0.67 | Istanbul (0.37) | Cape Town (0.67) |

**Interpretation.** Capacity is a consistent, moderate-to-strong predictor of advertised price. The
association is stronger in Sydney, Cape Town and Mexico City and weaker in Bangkok and Istanbul —
markets where low-price, high-capacity listings are more common. This is a monotonic association,
not proof that adding a bedroom raises price by any fixed amount.

### H3 — Review activity and review score

**Deferred.** The supplied `Reviews.csv` is truncated to 19.5% of records, so a review-count/score
correlation would be biased. The notebook cell runs automatically once the complete file is present.
No conclusion is reported here.

### Sensitivity to extreme prices

Re-running H1 and H2 with per-city far-out prices removed leaves conclusions intact:

| City | ε² (trimmed) | ρ accommodates (trimmed) |
|---|---:|---:|
| Paris | 0.083 | 0.507 |
| New York | 0.422 | 0.537 |
| Cape Town | 0.136 | 0.627 |

The findings are therefore not an artefact of a handful of luxury listings.

---

## 7. Visualisations

All figures are in `outputs/figures/` at 300 dpi and are embedded in the notebook.

| Figure | File | Shows |
|---|---|---|
| 1 | `fig01_listings_by_city.png` | Listing supply by city |
| 2 | `fig02_price_by_city_log.png` | Within-city price distributions (log scale) |
| 3 | `fig03_room_type.png` | Room-type mix and price by room type |
| 4 | `fig04_property_types.png` | Top 15 property types |
| 5 | `fig05_review_scores.png` | Review-score distribution and by room type |
| 6 | `fig06_capacity_vs_price.png` | Capacity vs price (focal cities) |
| 7 | `fig07_review_activity.png` | Review activity over time (provisional) |
| 8 | `fig_missingness.png` | Missing values by column |

---

## 8. Limitations

- **Currency.** No currency column; only within-city price analysis is valid. Cross-city price-level
  claims are excluded by design.
- **Missing attributes.** `district` 86.8%, host response/acceptance ~40–46%, review scores 32.7%,
  `bedrooms` 10.5%. Pairwise deletion shrinks samples and may bias score and bedroom results.
- **Unequal city sizes.** Hong Kong (7,087) has far less power than Paris (64,628); small-market
  effects are less precise.
- **Duplicate review IDs.** 160 reported; unverifiable on the truncated extract. They are documented
  and not blindly deleted.
- **Uneven review activity.** Review counts depend on listing age and market; they are not a
  satisfaction measure.
- **Missing district data.** Neighbourhood-level conclusions are not defensible on this extract.
- **Extreme prices.** Flagged per city and tested for sensitivity; results hold, but advertised
  luxury prices still inflate means.
- **No bookings or occupancy.** Prices are advertised prices, not revenue or profit.
- **Truncated Reviews file.** Review-activity metrics are provisional; H3 is deferred.
- **Association ≠ causation.** No causal claim is made about room type, capacity or reviews.

---

## 9. Recommendations

1. **Price by room type, never by city average.** Within every city, room type separates the price
   distribution. A single city-wide median hides a 2–3× gap between entire places and shared rooms
   in Sydney and New York.
2. **Treat capacity as a pricing anchor.** Capacity correlates with price at ρ ≈ 0.5–0.7 in most
   markets. Hosts and analysts should benchmark against comparable-capacity listings, not the city
   median.
3. **Do not generalise the room-type ordering across cities.** Cape Town and Bangkok behave
   differently from Paris and New York; recommendations must be market-specific.
4. **Prioritise completing the Reviews dataset** before making any review-activity claim; the
   current extract is unusable for H3.
5. **Communicate uncertainty with effect sizes, not just p-values.** Report ε² and ρ alongside
   significance, and state the currency context in every price statement.
