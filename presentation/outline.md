# 5–10 Minute Presentation Outline

**Target:** ~8 minutes · 9 slides · Track B (Data Science)
**Files:** `notebooks/01_airbnb_trackB.ipynb`, `outputs/figures/`, `reports/analytical_report.md`
**Repo:** https://github.com/nathanokello/-airbnb-market-intelligence-track-b

> **Ready-to-present deck:** open `presentation/slides.html` in a browser.
> `←` / `→` to navigate, `N` for speaker notes, `Ctrl+P` to export a PDF.
> Every figure is embedded, so it works offline with no setup.

---

### Slide 1 — Title & hook (30 s)
- "What actually drives Airbnb prices? Not the city average."
- Track B, AnalystLab Africa Week 1. 279,712 listings, 10 cities, 5.37M reviews (extract).
- **Say:** prices are advertised prices in local currency — not revenue.

### Slide 2 — Business problem (60 s)
- Stakeholders see one number per city; that hides the room-type mix.
- Three questions: room type, capacity, review activity.
- Intended user: market analyst / prospective host. Decision: which room type and capacity to list.

### Slide 3 — Data & integrity (60 s)
- Listings: 279,712 × 33 — matches brief. `listing_id` unique, 0 orphan reviews.
- Prices already numeric; 113 non-positive removed → 279,599.
- Show `fig_missingness.png`: district 87%, host response 46%, scores 33%, bedrooms 10.5%.
- **Honesty point:** Reviews.csv supplied is truncated (1.05M of 5.37M rows) → review tests deferred.

### Slide 4 — Supply & market shape (60 s)
- Show `fig01_listings_by_city.png`: Paris 64,628 → Hong Kong 7,087.
- Show `fig02_price_by_city_log.png`: distributions differ in *shape*, not comparable in level.
- Key line: "Equal listing counts are not equal market power."

### Slide 5 — Room type is the big separator (90 s)
- Show `fig03_room_type.png`.
- H1: Kruskal–Wallis + Dunn, ε² effect size.
- Paris ε²=0.08 (medium) vs New York 0.41, Sydney 0.43 (large).
- Cape Town/Bangkok: hotel rooms price near entire places → market-specific.

### Slide 6 — Capacity is a pricing anchor (60 s)
- Show `fig06_capacity_vs_price.png`.
- Spearman: accommodates ρ 0.31–0.68; bedrooms 0.37–0.67, all p < 0.001.
- Practical message: benchmark against comparable capacity, not city median.

### Slide 7 — Robustness (45 s)
- Sensitivity: remove per-city Q3+3·IQR extremes → conclusions unchanged.
- Paris ε² 0.083, NY 0.422, Cape Town 0.136.

### Slide 8 — Limitations (60 s)
- Currency: within-city only. Missing district/host response/scores.
- Unequal city sizes. Duplicate review IDs investigated, not deleted.
- No bookings/occupancy. Association ≠ causation.
- Reviews truncation → H3 pending full file.

### Slide 9 — Recommendations & contribution (60 s)
1. Price by room type, never city average.
2. Anchor on capacity.
3. Market-specific room-type ordering.
4. Complete Reviews dataset before review claims.
5. Report effect sizes with p-values.
- **My contribution:** data audit, cleaning log, EDA figures, H1/H2 with sensitivity, report + reproduction.

---

## Delivery tips
- Rehearse once with a timer; aim 7:30–8:30.
- Point at the figure, then state the number, then the meaning — one sentence each.
- Say "advertised price" and "local currency" at least once per results slide.
- End on the recommendation, not the limitations.

## Demo order (if screen-sharing)
1. Notebook top-to-bottom (already executed).
2. `outputs/figures/` gallery.
3. `cleaning_log.md` → `reports/analytical_report.md` → `docs/data_quality_summary.md`.
