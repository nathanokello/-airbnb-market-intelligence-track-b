# Airbnb Pricing, Location & Listing Characteristics
## Statistical Analysis Report — Track B (Data Science)

**Programme:** AnalystLab Africa Experience Lab · Week 1 · Batch G
**Author:** Nathan Okello
**Repository:** https://github.com/nathanokello/-airbnb-market-intelligence-track-b
**Date:** 2026-12-09
**Data:** Airbnb Listings (279,712 records) and Reviews (complete extract: 5,373,143 records)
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
| `Reviews.csv` | **5,373,143** | 4 | Review activity (complete extract) |
| `Listings_data_dictionary.csv` | 33 | 2 | Field definitions |
| `Reviews_data_dictionary.csv` | 4 | 2 | Field definitions |

**Key integrity results.** `listing_id` is a clean primary key (0 duplicates). Every
`Reviews.listing_id` matches a listing (0 orphans). `(listing_id, review_id)` is unique across all
5,373,143 rows. The 160 duplicate `review_id` values reported in the brief are **confirmed on the
complete extract** (320 rows involved): every repeated id sits on a *different* listing, so these
are identifier collisions between distinct reviews rather than duplicated records — all rows are
retained, and none was deleted.

**Data dictionaries applied.** Both dictionaries were read field by field. Three definitions changed
how the data is handled: (i) `price` is documented as "Listing price (in each country's currency)",
which confirms the within-city-only rule; (ii) `review_scores_rating` is the **0–100 overall**
rating while the six sub-scores are **0–10**, so they are never pooled; (iii) `host_response_rate`
and `host_acceptance_rate` are documented as percentages but are stored as **proportions in [0, 1]**
(observed values 0, 0.5, 0.67, 1.0) — rank tests are unaffected, but the report never describes them
as 0–100%. The dictionaries also confirm that **no review-count field exists** in `Listings.csv`,
which is why review activity can only come from `Reviews.csv` and why the complete file was
essential for H3 (see the truncation note below).

**Preparation decisions (full detail in `cleaning_log.md`).**
- `price` is already an integer in local currency — no text parsing required.
- 113 non-positive prices removed; 279,599 listings retained.
- Far-out extremes flagged per city at `Q3 + 3·IQR` (not deleted); sensitivity check re-runs the
  H1 and H2 tests without them in all 10 cities.
- Missing values are **not imputed**: `district` 86.8%, host response 46.0%, review scores 32.7%,
  `bedrooms` 10.5%. Each test reports its own pairwise n.
- All price analysis is **within-city**; no raw cross-currency comparison is made.
- **Duplicate `review_id` values (160 ids / 320 rows): investigated and retained, not deleted.** Each
  repeated id appears on a *different* listing and the `(listing_id, review_id)` pair is unique across
  all 5,373,143 rows, so these are distinct reviews sharing an identifier, not duplicated records.
  Counts are computed on the unique pair.

**Critical data-quality finding — truncation caught and resolved.** The first copy of `Reviews.csv`
supplied to this project contained exactly 1,048,575 rows (2²⁰ − 1) and was sorted by `listing_id`
ascending, i.e. cut off at the end of that sort. The loss was therefore **systematic, not random**:
coverage ran 24.2% / 22.7% / **9.2%** across `listing_id` bands, 123,906 listings were never
covered, and only 11.7% of listings had any review record. Review-activity conclusions on that
extract would have been biased toward older listings. The **complete 5,373,143-row file was recovered
from the original uploaded archive** and re-verified from its installed path (0 orphan reviews, 160
duplicated `review_id` values with 0 duplicated `(listing_id, review_id)` pairs). All results below
use the complete file; the truncated copy is retained locally for the audit trail only.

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
| Supporting 2 | Do listing-level review scores differ by room type? | All room types share one rating distribution | At least one differs | Kruskal–Wallis + Dunn | ε² |
| Supporting 3 | Are host response/acceptance indicators associated with review scores? | No monotonic association | Association exists | Spearman ρ | ρ |
| Supporting 4 | Is review activity associated with review score? | No monotonic association | Association exists | Spearman ρ | ρ |

**Why these variables.** `price` is the outcome; `room_type`, `accommodates` and `bedrooms` are
listing characteristics available at listing time; `review_scores_rating` and the host indicators
describe the guest-experience side.

**Expected outcome.** Price should rise from shared → private → entire place, and with capacity, but
the strength should vary by market. Review scores should barely differ by room type, while host
responsiveness should show a weak positive link to ratings. Review count and score are expected to
be weakly related.

**H4 (Supporting 2)** is included precisely to demonstrate the gap between statistical and practical
significance: it is expected to be "significant" in every city while being practically negligible.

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

**Reporting p-values.** At these sample sizes most p-values underflow float64 and are exactly `0.0`
in the exported numeric `p_value` column. Such values are displayed as **`< 0.001`** (column
`p_display` in `outputs/tables/*.csv`); the exact numeric values, including the underflowed zeros,
are kept alongside them.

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

**Interpretation.** Capacity is **moderately to strongly associated with advertised price in every
city**. The association is strongest in Sydney, Cape Town and Mexico City and weakest in Bangkok and
Istanbul — markets where low-price, high-capacity listings are more common. This is a monotonic
association, not proof that adding a bedroom raises price by any fixed amount.

### H3 — Review activity and review score

On the complete extract, **193,556 of 279,712 listings (69.2%)** have at least one review;
86,156 (30.8%) have none. Reviews span 2008-11-16 → 2021-03-01, peaking in October 2019
(168,432 reviews). The association between review count and listing rating is **weak and negative in
every city**:

| City | n (rated listings with reviews) | ρ | p |
|---|---:|---:|---|
| Hong Kong | 3,778 | −0.032 | 4.6e-02 |
| Rome | 20,892 | −0.128 | 1.3e-76 |
| Paris | 48,036 | −0.181 | < 0.001 |
| Istanbul | 11,229 | −0.193 | 2.4e-94 |
| Cape Town | 13,435 | −0.199 | 9.2e-120 |
| Bangkok | 11,181 | −0.201 | 1.4e-102 |
| Sydney | 22,376 | −0.208 | 1.8e-217 |
| New York | 26,777 | −0.228 | < 0.001 |
| Mexico City | 14,484 | −0.253 | 7.5e-210 |
| Rio de Janeiro | 16,118 | −0.279 | 4.2e-286 |

Pooled across cities: **ρ = −0.205** (n = 188,306, p < 0.001).

**Interpretation.** More reviews go with a *slightly lower* average rating, not a higher one, and
the effect is small everywhere (|ρ| ≤ 0.28). Two explanations are **plausible but not tested here**,
and this data cannot separate them:

1. **Aggregation and regression to the mean.** A listing's rating is the aggregate of its own
   reviews. A listing with three reviews has a noisy average that can sit well above the market
   mean; as reviews accumulate, the average converges toward the market mean, pulling
   above-average early ratings down.
2. **Exposure.** More reviews means a longer, more exposed booking history, so more opportunity for
   a negative experience to appear.

**This is not evidence that more reviews cause a lower rating.** Review count is not randomly
assigned — older and more popular listings accumulate more reviews, and those listings differ in
many other ways. The measured association is a fact; the aggregation story is a candidate
explanation that was not tested, and how much of the association it explains is unknown. Review
volume should not be used as a quality signal in either direction.

### H4 — Listing-level review scores differ across room types within a city

All ten cities reject H₀ (p < 0.001), but every effect size is **negligible to small**
(ε² ≤ 0.023):

| City | n (rated listings) | H | ε² | Practical size | Median rating (entire / private / hotel / shared) |
|---|---:|---:|---:|---|---|
| Hong Kong | 3,778 | 88.1 | 0.023 | small | 94 / 92 / 90 / 95 |
| Istanbul | 11,229 | 161.6 | 0.014 | small | 96 / 98 / 91 / 100 |
| Rio de Janeiro | 16,118 | 152.9 | 0.009 | negligible | 98 / 100 / 96 / 100 |
| Mexico City | 14,484 | 92.0 | 0.006 | negligible | 97 / 98 / 97 / 97 |
| New York | 26,777 | 173.1 | 0.006 | negligible | 97 / 96 / 91 / 95 |
| Rome | 20,893 | 66.6 | 0.003 | negligible | 96 / 95 / 94 / 93 |
| Sydney | 22,376 | 65.2 | 0.003 | negligible | 97 / 97 / 93 / 93 |
| Bangkok | 11,181 | 22.2 | 0.002 | negligible | 96 / 96 / 95 / 97 |
| Paris | 48,036 | 73.6 | 0.002 | negligible | 95 / 96 / 94 / 93 |
| Cape Town | 13,435 | 15.0 | 0.001 | negligible | 98 / 98 / 97 / 92 |

**Interpretation.** This is the clearest practical-significance result in the project: the room-type
difference in ratings is detectable at sample sizes of 3,000–48,000, yet the four room-type **median**
ratings fall within a band of just **1 to 9 points on a 0–100 scale** across the ten cities (widest
in Istanbul, narrowest in Mexico City). Guests rate the *accommodation type* almost identically. Any
business claim built on "hotel rooms get worse ratings" would be overstated.

### H5 — Host performance indicators and review scores

| City | ρ (host response rate ~ rating) | ρ (host acceptance rate ~ rating) |
|---|---:|---:|
| Paris | 0.167 | −0.013 |
| Rome | 0.162 | 0.080 |
| New York | 0.116 | −0.034 |
| Hong Kong | 0.112 | −0.074 |
| Cape Town | 0.111 | −0.016 |
| Mexico City | 0.098 | 0.002 |
| Istanbul | 0.097 | −0.071 |
| Sydney | 0.095 | −0.021 |
| Rio de Janeiro | 0.057 | 0.027 |
| Bangkok | 0.029 | 0.035 |

**Interpretation.** Faster host response is weakly but **consistently** associated with higher
listing ratings (ρ 0.03–0.17, p < 0.05 in all ten cities) — a small, directionally reliable signal.
Host acceptance rate shows no meaningful association (ρ between −0.07 and +0.08, mixed signs, two
cities non-significant), so it is reported as a **null finding**: accepting more bookings does not
detectably affect ratings in this extract.

### Per-hypothesis limitations

| Hypothesis | Limitation specific to this test |
|---|---|
| **H1** price by room type | ε² depends on group size — Paris (64,628) yields smaller ε² than Sydney (33,630) for a similar price gap, so effect sizes are not directly comparable across cities of different size. Observational: room type is not randomly assigned, so H1 cannot establish that room type *causes* the price difference; room type is also confounded with neighbourhood and property type. |
| **H2** capacity vs price | Pairwise deletion on `bedrooms` removes 10.5% of listings and those are likely smaller properties, which may inflate the association. ρ measures monotonic association only, not the size of a price change per extra bedroom. Capacity is itself bundled with location and property type. |
| **H4** rating by room type | Only 67.3% of listings have a rating, and unrated listings are not a random subset (typically newer or inactive), so the result describes **rated listings only**. Ratings are also the platform's aggregate and may be censored near 100, which compresses differences. |
| **H5** host indicators vs rating | `host_response_rate` is missing for 46% of listings and `host_acceptance_rate` for 40%, so each city keeps only ~25–55% of listings (e.g. Hong Kong n = 3,174). Response rate is a coarse, self-reported platform estimate, and a host with many listings is repeated across listings, so observations are not fully independent. |
| **H3** review activity vs review score | Tested on the complete extract (188,306 rated listings with reviews). A listing's rating is an aggregate of its own reviews, so the two variables are structurally linked; how much of the observed association that aggregation explains was **not tested** here. Review counts also depend on listing age and market, so the association is not a satisfaction measure. |

### Sensitivity to extreme prices

Re-running H1 and H2 with per-city far-out prices removed (`Q3 + 3·IQR`) leaves every conclusion
intact across **all 10 cities**:

| City | ε² (full) | ε² (trimmed) | ρ accommodates (full) | ρ accommodates (trimmed) |
|---|---:|---:|---:|---:|
| Sydney | 0.427 | 0.430 | 0.680 | 0.647 |
| New York | 0.414 | 0.422 | 0.554 | 0.537 |
| Mexico City | 0.328 | 0.345 | 0.557 | 0.551 |
| Hong Kong | 0.266 | 0.278 | 0.513 | 0.507 |
| Istanbul | 0.216 | 0.222 | 0.506 | 0.493 |
| Rome | 0.153 | 0.157 | 0.494 | 0.482 |
| Rio de Janeiro | 0.153 | 0.149 | 0.518 | 0.483 |
| Cape Town | 0.141 | 0.136 | 0.671 | 0.627 |
| Paris | 0.083 | 0.083 | 0.529 | 0.507 |
| Bangkok | 0.048 | 0.054 | 0.313 | 0.280 |

**What changes and what does not.** No result flips direction and no city loses significance: every
city still rejects H₀ for room type and still shows a positive capacity–price association. Three
effect-size *bands* move at the margin, and they are reported here rather than hidden:

- **Cape Town** — ε² falls from 0.141 to 0.136, moving the Kruskal–Wallis effect from **large** to
  **medium**.
- **Istanbul** (ρ 0.506 → 0.493) and **Rio de Janeiro** (ρ 0.518 → 0.483) — the capacity
  association moves from the **strong** to the **moderate** band.
- **Bangkok** — ρ falls from 0.313 to 0.280, moving the capacity association from **moderate** to
  **small**.

The largest movement in any reported statistic is |Δρ| = 0.044 (Cape Town). The findings are
therefore not an artefact of a handful of luxury listings, although the size of the room-type effect
in Cape Town and the strength of the capacity association in three markets are sensitive to a
handful of extreme listings.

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
| 7 | `fig07_review_activity.png` | Review activity over time (complete extract, 5.37M reviews) |
| 8 | `fig_missingness.png` | Missing values by column |
| 9 | `fig08_host_response_vs_rating.png` | Host response rate vs review score (focal cities) |

---

## 8. Limitations

- **Currency.** No currency column; only within-city price analysis is valid. Cross-city price-level
  claims are excluded by design.
- **Missing attributes.** `district` 86.8%, host response/acceptance ~40–46%, review scores 32.7%,
  `bedrooms` 10.5%. Pairwise deletion shrinks samples (e.g. Hong Kong H4 n = 3,778 vs 7,087 listings)
  and may bias score and host-indicator results.
- **Unequal city sizes.** Hong Kong (7,087) has far less power than Paris (64,628); small-market
  effects are less precise.
- **Duplicate review IDs.** 160 repeated ids (320 rows) confirmed on the complete extract; each
  repeated id sits on a **different listing** and the `(listing_id, review_id)` pair is unique, so
  they are identifier collisions rather than duplicated records. All rows are retained and flagged;
  nothing was deleted.
- **Uneven review activity.** Review counts depend on listing age and market; they are not a
  satisfaction measure.
- **Missing district data.** Neighbourhood-level conclusions are not defensible on this extract.
- **Extreme prices.** Flagged per city and tested for sensitivity in all 10 cities; direction and
  significance hold, three effect-size bands shift at the margin (see §6), and advertised luxury
  prices still inflate means.
- **No bookings or occupancy.** Prices are advertised prices, not revenue or profit.
- **Truncated Reviews file — resolved.** The first supplied copy held 19.5% of the rows with
  non-random coverage; the complete file was recovered from the original archive and re-verified
  before any review analysis was run. The audit trail is in `cleaning_log.md` §1.1.
- **Rating/review entanglement.** A listing's rating is an aggregate of its reviews, so aggregation
  is a plausible contributor to the review-count ↔ rating relationship (H3). How much it explains was
  not tested, and the relationship is not read as causal.
- **Uneven review activity.** 30.8% of listings have no review record at all; review counts depend
  on listing age and market. They are not a satisfaction measure.
- **Association ≠ causation.** No causal claim is made about room type, capacity or reviews.

---

## 9. Recommendations

1. **Price by room type, never by city average.** Within every city, room type separates the price
   distribution. A single city-wide median hides a 2–3× gap between entire places and shared rooms
   in Sydney and New York.
2. **Benchmark against comparable capacity.** Capacity is associated with advertised price at
   ρ ≈ 0.5–0.7 in most markets. Hosts and analysts should benchmark against comparable-capacity
   listings, not the city median — the association is not a causal claim about what an extra bedroom
   would fetch.
3. **Do not generalise the room-type ordering across cities.** Cape Town and Bangkok behave
   differently from Paris and New York; recommendations must be market-specific.
4. **Do not use review volume as a quality signal.** More reviews go with a slightly *lower* average
   rating (ρ ≈ −0.21 pooled). A plausible, untested explanation is aggregation — a listing's rating
   is an average of its own reviews — but the share of the association that aggregation explains was
   not measured. Either way, review count is not a quality measure.
5. **Communicate uncertainty with effect sizes, not just p-values.** Report ε² and ρ alongside
   significance, and state the currency context in every price statement.
6. **Respond quickly to guests, but do not oversell the effect.** Host response rate is the only
   host indicator weakly associated with ratings (ρ ≤ 0.17); acceptance rate shows no measurable
   relationship, so hosts should be supported on responsiveness without being promised a rating
   gain.
7. **Do not market room type as a quality signal.** The room-type median ratings fall within 1–9
   points of each other on a 100-point scale — negligible in practice despite statistical
   significance.
