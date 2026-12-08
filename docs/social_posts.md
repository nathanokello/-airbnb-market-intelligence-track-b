# Professional Development Posts (drafts)

Adjust wording and add your own voice before publishing. Replace `[Your name]` and the repo link.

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
> • Statistical significance is cheap at this scale — I reported effect sizes (ε², ρ) so the size of
>   each effect is visible.
>
> Key discipline: every city prices in its own currency, so all comparisons were within-city. Prices
> are advertised prices, not revenue — and association is not causation.
>
> Data-quality note: the supplied Reviews extract was truncated to ~19.5% of records, so review
> activity tests were deferred rather than reported on biased data.
>
> Tools: Python, pandas, DuckDB, SciPy, scikit-posthocs, Matplotlib/Seaborn. No Excel.
>
> Repo: [link] · Report: [link]
>
> #AnalystLabAfrica @AnalystLab Africa

---

## X (Twitter)

> Airbnb pricing, Track B 🔎
>
> 279,712 listings · 10 cities
> Room type separates advertised price in every city — but the ordering flips by market.
> Capacity is a consistent anchor (ρ up to 0.68).
> Within-city only: every city has its own currency.
>
> Python · DuckDB · SciPy · no Excel
> #AnalystLabAfrica @analystlabafric

> (2/2) Data-quality honesty: supplied Reviews file was truncated to 19.5% of rows, so review-activity
> tests were deferred — not faked. Effect sizes reported alongside p-values.
> #AnalystLabAfrica

---

## Checklist

- [ ] Replace `[Your name]`, repo and report links.
- [ ] Attach 1–2 figures (e.g. `fig02`, `fig03`) to the LinkedIn post.
- [ ] Tag **AnalystLab Africa** on LinkedIn and **@analystlabafric** on X.
- [ ] Include **#AnalystLabAfrica** on both.
- [ ] Publish after the GitHub repo is public.
