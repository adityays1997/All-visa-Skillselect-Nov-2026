"""Rebuild the charts in reports/figures, reports/summary.md and data/processed.

    python scripts/make_report.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from skillselect import analysis, plots  # noqa: E402
from skillselect.load import list_tables, load_table  # noqa: E402

FIG = ROOT / "reports" / "figures"


def main() -> None:
    for name, fn in plots.ALL.items():
        print("figure", fn(FIG / name).relative_to(ROOT))

    month = load_table("eoi_by_status")["as_at_month"].max().strftime("%B %Y")
    fmt = lambda df: df.rename(index=lambda p: p.strftime("%Y-%m")) if hasattr(df.index, "strftime") else df  # noqa: E731
    sections = [
        "# SkillSelect EOI summary, all visas",
        "",
        f"Latest snapshot: **{month}**. Counts are EOIs, not people. Cells under 20 are hidden by "
        "SkillSelect; in these tables a hidden cell counts as 1, so totals are lower bounds.",
        "",
        f"## All visas by status ({month})",
        "",
        analysis.overview().to_markdown(),
        "",
        "## Pool (SUBMITTED) by month, skilled visas",
        "",
        fmt(analysis.pool_trend()).to_markdown(floatfmt=".0f"),
        "",
        "## Lowest points score in INVITED status, by month",
        "",
        "This is the lowest score held by any EOI in invited status at month end, not an invitation "
        "cut-off. Scores can change after an invitation (for example a birthday), so treat low values with care.",
        "",
        fmt(analysis.min_invited_points()).to_markdown(),
        "",
        f"## Points of INVITED EOIs ({month}, % of each visa)",
        "",
        analysis.invited_points_share().to_markdown(),
        "",
    ]
    for visa in ("190", "491SNR"):
        sections += [f"## {visa} by nominated state ({month})", "", analysis.state_snapshot(visa).to_markdown(), "",
                     f"## {visa}: points of INVITED EOIs by state ({month})", "",
                     analysis.invited_points_by_state(visa).to_markdown(), ""]
    sections += [f"## Top 25 occupations in the pool, skilled visas combined ({month})", "",
                 analysis.occupation_snapshot(top=25).reset_index().to_markdown(index=False), ""]
    (ROOT / "reports" / "summary.md").write_text("\n".join(sections))
    print("report reports/summary.md")

    processed = ROOT / "data" / "processed"
    processed.mkdir(parents=True, exist_ok=True)
    for name in list_tables():
        df = load_table(name)
        for col in df.columns:
            if str(df[col].dtype).startswith("period"):
                df[col] = df[col].astype(str)
        df.to_csv(processed / f"{name}.csv.gz", index=False)
    print("processed", len(list_tables()), "tables")


if __name__ == "__main__":
    main()
