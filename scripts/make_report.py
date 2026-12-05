"""Rebuild the charts in reports/figures, reports/summary.md and data/processed.

    python scripts/make_report.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from skillselect import analysis, chances, plots  # noqa: E402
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

    write_chances()

    processed = ROOT / "data" / "processed"
    processed.mkdir(parents=True, exist_ok=True)
    for name in list_tables():
        df = load_table(name)
        for col in df.columns:
            if str(df[col].dtype).startswith("period"):
                df[col] = df[col].astype(str)
        df.to_csv(processed / f"{name}.csv.gz", index=False)
    print("processed", len(list_tables()), "tables")


def md(df, index=True) -> str:
    """Markdown table with thousands separators and blanks instead of nan."""
    df = df.copy()
    for c in df.columns:
        if c in ("live", "invited_or_lodged"):
            df[c] = df[c].map(lambda v: f"{int(v):,}")
        elif df[c].dtype.kind == "f":
            df[c] = df[c].map(lambda v: "" if v != v else f"{v:.1f}")
    return df.to_markdown(index=index, disable_numparse=True)


def write_chances() -> None:
    period = chances.period_label()
    pts = chances.by_points().loc[60:115]
    occ = {v: chances.by_occupation(v) for v in chances.MAIN_VISAS}
    cols = ["live", "invited_or_lodged", "rate_%"]

    def occ_table(d):
        return md(d[cols].reset_index(), index=False)

    s = [
        "# Who gets invited? Invitation rates from SkillSelect EOI data",
        "",
        f"Period: **{period}** (last 6 month-end snapshots pooled).",
        "",
        "SkillSelect doesn't publish invitation rates, so this uses a proxy:",
        "",
        "> **invitation rate** = (INVITED + LODGED) / (SUBMITTED + INVITED + LODGED)",
        "",
        "That is: of the EOIs that are still live, what share have been invited (and either not lodged yet, "
        "or lodged a visa application). Hidden cells (`<20`) are counted as 10. Groups with few live EOIs are left out. "
        "Use these numbers to compare groups. They are not anyone's personal odds, and they say nothing about "
        "future rounds. Not migration advice.",
        "",
        "## By visa",
        "",
        md(chances.by_visa()),
        "",
        "## By points score (%)",
        "",
        "Blank = fewer than 300 live EOIs at that score.",
        "",
        md(pts),
        "",
        "## By points factor (%)",
        "",
        "`Y` = has the factor, `N` = doesn't. English test and partner columns are the points claimed.",
        "",
        md(chances.factor_table().reset_index(), index=False),
        "",
    ]
    for v in ("190", "491SNR"):
        s += [f"## {v}: by nominated state", "", md(chances.by_state(v)), "",
              f"## {v}: by state and points (%)", "", "Blank = fewer than 200 live EOIs.", "",
              md(chances.by_state_points(v).loc[65:115]), ""]
    for v in chances.MAIN_VISAS:
        d = occ[v]
        s += [f"## {v}: occupations with the highest invitation rate", "",
              f"Occupations with at least 500 live EOIs over the period ({len(d)} occupations).", "",
              occ_table(d.head(25)), "",
              f"## {v}: big occupations with the lowest invitation rate", "",
              occ_table(d.sort_values("live", ascending=False).head(60).sort_values("rate_%").head(15)), ""]
    (ROOT / "reports" / "invitation_chances.md").write_text("\n".join(s))
    print("report reports/invitation_chances.md")


if __name__ == "__main__":
    main()
