"""Look up one occupation across every visa in the latest snapshot.

    python scripts/lookup.py 261313                       # Software Engineer, all visas
    python scripts/lookup.py 233211 --visa 190 --state VIC
    python scripts/lookup.py "registered nurse"           # search by name
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from skillselect import analysis, chances  # noqa: E402
from skillselect.load import load_table  # noqa: E402


def find_code(text: str) -> str:
    if text.isdigit():
        return text
    occ = load_table("eoi_by_occupation")[["anzsco", "occupation"]].drop_duplicates()
    hits = occ[occ["occupation"].str.contains(text, case=False)]
    if hits.empty:
        sys.exit(f"No occupation matching '{text}'")
    if len(hits) > 1:
        print(hits.to_string(index=False))
        sys.exit("\nSeveral matches, rerun with the ANZSCO code.")
    return hits.iloc[0]["anzsco"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("occupation", help="6-digit ANZSCO code or part of the occupation name")
    ap.add_argument("--visa", help="189, 190, 491SNR or 491FSR (default: summary across all visas)")
    ap.add_argument("--state", help="Nominated state, e.g. NSW, VIC, WA, ANY (190 / 491SNR only)")
    args = ap.parse_args()

    code = find_code(args.occupation)
    print(f"\nANZSCO {code}, latest snapshot. <NA> = hidden (under 20) or none.\n")
    print(analysis.occupation_by_visa(code).to_string())

    rows = []
    for v in chances.MAIN_VISAS:
        o = chances.by_occupation(v, min_live=1)
        o = o[o.index.get_level_values("anzsco") == code]
        if not o.empty:
            rows.append(o.droplevel("occupation").rename(index={code: v}))
    if rows:
        print(f"\nInvitation rate, {chances.period_label()} (see reports/invitation_chances.md):\n")
        import pandas as pd

        print(pd.concat(rows).rename_axis("visa").to_string())

    if args.visa:
        print(f"\nPoints x status for {args.visa}, state={args.state or 'all'} (hidden cells counted as 1):\n")
        print(analysis.lookup(code, args.visa, args.state).to_string())
        print(f"\nMonthly trend for {args.visa}:\n")
        print(analysis.occupation_trend(code, args.visa).to_string())


if __name__ == "__main__":
    main()
