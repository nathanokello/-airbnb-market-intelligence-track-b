# Professional Development Posts (drafts)

Replace `[Your name]` with **Nathan Okello**. The repo link is live — do not leave the placeholder.

**Repo:** https://github.com/nathanokello/-airbnb-market-intelligence-track-b
**Report:** `reports/analytical_report.md` in the repo
**Figures to attach:** `outputs/figures/fig02_price_by_city_log.png`, `outputs/figures/fig03_room_type.png`

---

## LinkedIn

> **What actually drives Airbnb prices? Not the city average.**
>
> For my AnalystLab Africa Week 1 project (Track B — Data Science), I analysed 279,712 Airbnb
> listings across 10 cities to test how advertised price varies by room type, capacity and review
> activity.
>
> A few things the data made clear:
> • Room type separates price in every city — but the ordering is not universal. Entire places
>   command a premium in Paris, Sydney and New York, while Cape Town and Bangkok behave differently.
> • Capacity is a consistent pricing anchor (Spearman ρ ≈ 0.5–0.7 across most markets).
> • Ratings differ by room type in all 10 cities, but by about **one point on a 100-point scale** —
>   significant in theory, negligible in practice. Effect sizes told the story that p-values hid.
> • Statistical significance is cheap at this scale — so I reported ε² and ρ alongside every p-value.
>
> Key discipline: every city prices in its own currency, so all comparisons were within-city. Prices
> are advertised prices, not revenue — and association is not causation.
>
> Data-quality note: the supplied Reviews extract was truncated to ~19.5% of records, so review
> activity tests were deferred rather than reported on biased data.
>
> Tools: Python, pandas, DuckDB, SciPy, scikit-posthocs, Matplotlib/Seaborn. No Excel.
>
> Repo: https://github.com/nathanokello/-airbnb-market-intelligence-track-b
> Report: https://github.com/nathanokello/-airbnb-market-intelligence-track-b/blob/main/reports/analytical_report.md
>
> #AnalystLabAfrica @AnalystLab Africa

---

## X (Twitter)

> Airbnb pricing, Track B 🔎
>
> 279,712 listings · 10 cities
> Room type separates advertised price in every city — but the ordering flips by market.
> Capacity is a consistent anchor (ρ up to 0.68).
> Ratings differ by room type by ~1 point — significant, but negligible.
> Within-city only: every city has its own currency.
>
> Python · DuckDB · SciPy · no Excel
> #AnalystLabAfrica @analystlabafric
> https://github.com/nathanokello/-airbnb-market-intelligence-track-b

> (2/2) Data-quality honesty: supplied Reviews file was truncated to 19.5% of rows, so review-activity
> tests were deferred — not faked. Effect sizes reported alongside p-values.
> #AnalystLabAfrica

---

## Checklist

- [x] Replace `[Your name]` → **Nathan Okello**
- [x] Repo and report links inserted
- [ ] Attach 1–2 figures (`fig02_price_by_city_log.png`, `fig03_room_type.png`) to the LinkedIn post
- [ ] Tag **AnalystLab Africa** on LinkedIn and **@analystlabafric** on X
- [x] Include **#AnalystLabAfrica** on both
- [x] GitHub repo is public and live
