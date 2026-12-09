"""Phase 1 starter: inspect any CSV without assuming its schema.

Usage:
    .venv\\Scripts\\python.exe scripts\\00_inspect.py

Reads every CSV in data/raw/ and writes a plain-text profile to
docs/data_profile.txt: shape, dtypes, nulls and distinct counts.
Reviews.csv (5.4M rows) is profiled with DuckDB so it never loads fully
into memory.

Privacy: no sample rows are written. Raw rows in these files carry host
identifiers (host_id, host_since, host_location), reviewer identifiers
(reviewer_id, review_id) and free-text listing names, none of which are
needed for a schema profile and none of which belong in a published
artefact. Only aggregate structure is profiled.
"""
from __future__ import annotations

import sys
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "docs" / "data_profile.txt"

LARGE_ROW_THRESHOLD = 1_000_000

PRIVACY_NOTE = (
    "SAMPLE ROWS: withheld on purpose. Raw rows contain host identifiers, reviewer "
    "identifiers and free-text listing names, which are not published in this project."
)


def null_counts(df: pd.DataFrame) -> pd.Series:
    return df.isna().sum().sort_values(ascending=False)


def profile_pandas(path: Path, lines: list[str]) -> None:
    df = pd.read_csv(path, low_memory=False)
    lines.append(f"SHAPE: {df.shape[0]:,} rows x {df.shape[1]} cols\n")
    lines.append("DTYPES:")
    for col in df.columns:
        lines.append(f"  {col!r:45} {str(df[col].dtype):10} "
                     f"nulls={df[col].isna().sum():>9,}  distinct={df[col].nunique(dropna=True):>9,}")
    lines.append("")
    lines.append(PRIVACY_NOTE)
    lines.append("")


def profile_duckdb(path: Path, lines: list[str]) -> None:
    con = duckdb.connect()
    rel = "read_csv_auto(?)"
    count = con.execute(f"SELECT COUNT(*) FROM {rel}", [str(path)]).fetchone()[0]
    cols = con.execute(f"DESCRIBE SELECT * FROM {rel}", [str(path)]).df()
    lines.append(f"SHAPE: {count:,} rows x {len(cols)} cols\n")
    lines.append("COLUMNS:")
    for _, r in cols.iterrows():
        lines.append(f"  {r['column_name']!r:45} {r['column_type']}")
    lines.append("")
    lines.append(PRIVACY_NOTE)
    lines.append("")


def main() -> int:
    if not RAW.exists():
        print(f"No raw data folder at {RAW}", file=sys.stderr)
        return 1
    files = sorted(RAW.glob("*.csv"))
    if not files:
        print(f"No CSVs found in {RAW}. Add the four supplied files first.", file=sys.stderr)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = ["=" * 80, "DATA PROFILE - Phase 1 inspection", "=" * 80, ""]
    for path in files:
        lines.append("#" * 80)
        lines.append(f"FILE: {path.name}  ({path.stat().st_size / 1e6:,.2f} MB)")
        lines.append("#" * 80)
        try:
            if path.name.lower().startswith("review") and path.suffix == ".csv":
                profile_duckdb(path, lines)
            else:
                profile_pandas(path, lines)
        except Exception as exc:  # keep profiling other files
            lines.append(f"ERROR profiling {path.name}: {exc}\n")
        lines.append("")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
