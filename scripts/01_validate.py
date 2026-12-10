"""Independent validation of the Track B analysis.

Re-derives the headline numbers with a different tool (DuckDB vs pandas / raw SQL vs the
notebook's pandas path) and asserts they match the exported result tables.

Usage:
    .venv\\Scripts\\python.exe scripts\\01_validate.py

Exit code 0 = all checks passed.
"""
from __future__ import annotations

import sys
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
TAB = ROOT / "outputs" / "tables"
FIG = ROOT / "outputs" / "figures"

L = str(RAW / "Listings.csv").replace("\\", "/")
R = str(RAW / "Reviews.csv").replace("\\", "/")

results: list[tuple[str, bool, str]] = []


def check(name: str, passed: bool, detail: str = "") -> None:
    results.append((name, passed, detail))
    print(f"[{'PASS' if passed else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


def main() -> int:
    con = duckdb.connect()
    ldf = pd.read_csv(RAW / "Listings.csv", low_memory=False)

    # --- 1. Structural integrity -------------------------------------------
    duck_rows = con.execute(f"SELECT COUNT(*) FROM read_csv_auto('{L}')").fetchone()[0]
    check("Listings row count reconciles (pandas vs DuckDB)",
          len(ldf) == duck_rows == 279_712, f"pandas={len(ldf):,} duckdb={duck_rows:,}")

    dupes = int(ldf["listing_id"].duplicated().sum())
    check("listing_id is a unique primary key", dupes == 0, f"duplicates={dupes}")

    orphans = con.execute(f'''
        SELECT COUNT(*) FROM read_csv_auto('{R}') r
        LEFT JOIN read_csv_auto('{L}') l USING (listing_id)
        WHERE l.listing_id IS NULL
    ''').fetchone()[0]
    check("No orphan reviews (FK integrity)", orphans == 0, f"orphans={orphans:,}")

    # --- 2. Cleaning decisions ----------------------------------------------
    nonpos = int((ldf["price"] <= 0).sum())
    check("Non-positive prices identified and removed",
          nonpos == 113 and len(ldf[ldf["price"] > 0]) == 279_599,
          f"nonpositive={nonpos} analytic_sample={len(ldf[ldf['price'] > 0]):,}")

    dist_null = ldf["district"].isna().mean()
    check("District missingness ~86.8% (documented limitation)",
          abs(dist_null * 100 - 86.8) < 0.1, f"{dist_null*100:.1f}%")

    # --- 3. Exported results reproduce from raw ---------------------------
    df = ldf[ldf["price"] > 0].copy()
    from scipy import stats

    def eps(h: float, n: int, k: int) -> float:
        return (h - k + 1) / (n - k)

    h1 = pd.read_csv(TAB / "h1_focal_cities.csv")
    h2 = pd.read_csv(TAB / "h2_spearman.csv")

    for _, row in h1.iterrows():
        sub = df[df["city"] == row["city"]]
        groups = [g["price"].to_numpy() for _, g in sub.groupby("room_type") if len(g) >= 30]
        h, p = stats.kruskal(*groups)
        e2 = eps(h, sum(map(len, groups)), len(groups))
        ok = abs(h - row["H"]) < 1 and abs(e2 - row["epsilon_squared"]) < 1e-3
        check(f"H1 reproduces for {row['city']}", ok, f"H={h:,.1f} (table {row['H']}) eps2={e2:.4f}")

    for _, row in h2.iterrows():
        sub = df[df["city"] == row["city"]][[row["variable"], "price"]].dropna()
        rho, p = stats.spearmanr(sub[row["variable"]], sub["price"])
        ok = abs(rho - row["rho"]) < 0.002
        check(f"H2 reproduces for {row['city']} / {row['variable']}", ok,
              f"rho={rho:.3f} (table {row['rho']})")

    # --- 5. Reviews integrity ------------------------------------------------
    rev_rows = con.execute(f"SELECT COUNT(*) FROM read_csv_auto('{R}')").fetchone()[0]
    check("Reviews.csv row count matches the brief",
          rev_rows == 5_373_143, f"supplied={rev_rows:,} expected=5,373,143")

    dup_ids = con.execute(f'''
        SELECT COUNT(*) FROM (SELECT review_id FROM read_csv_auto('{R}') GROUP BY 1 HAVING COUNT(*) > 1)
    ''').fetchone()[0]
    check("Duplicate review_id values match the brief (160)", dup_ids == 160, f"found={dup_ids}")

    dup_pairs = con.execute(f'''
        SELECT COUNT(*) FROM (SELECT listing_id, review_id FROM read_csv_auto('{R}') GROUP BY 1,2 HAVING COUNT(*) > 1)
    ''').fetchone()[0]
    check("(listing_id, review_id) pair is unique", dup_pairs == 0, f"duplicate pairs={dup_pairs}")

    # --- 6. Deliverables present ---------------------------------------------
    figs = sorted(FIG.glob("*.png"))
    check("At least 5 visualisations exported", len(figs) >= 5, f"{len(figs)} figures")

    nb = ROOT / "notebooks" / "01_airbnb_trackB.ipynb"
    check("Notebook exists with outputs (executed)", nb.exists() and nb.stat().st_size > 100_000,
          f"{nb.stat().st_size/1024:.0f} KB" if nb.exists() else "missing")

    required_docs = [
        "README.md", "cleaning_log.md",
        "docs/data_quality_summary.md", "reports/analytical_report.md",
        "docs/success_criteria.md", "docs/contribution_and_collaboration.md",
        "docs/feedback_and_improvements.md", "docs/project_requirements.md",
    ]
    missing = [d for d in required_docs if not (ROOT / d).exists()]
    check("All required documentation present", not missing, f"missing={missing or 'none'}")

    passed = sum(1 for _, ok, _ in results if ok)
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
