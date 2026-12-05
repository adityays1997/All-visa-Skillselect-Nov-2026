"""Who gets invited? Invitation-rate estimates from the EOI snapshots.

SkillSelect doesn't publish invitation rates or track individual EOIs over
time, so this module uses a simple proxy:

    invitation rate = (INVITED + LODGED) / (SUBMITTED + INVITED + LODGED)

i.e. of the EOIs that are still live, what share have been invited (and either
not yet lodged, or lodged a visa application)? HOLD and CLOSED are left out
because they mix expired, withdrawn and finished EOIs.

To smooth out month-to-month swings (invitation rounds are lumpy) the counts
are pooled over the last ``months`` snapshots (default 6). Hidden cells
("<20") are counted as 10, the middle of 1-19, and groups with a small
denominator are dropped.

This is a relative indicator: good for comparing groups (visa vs visa, 85 vs 90
points, WA vs NSW), not a probability for any one person.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .load import load_table

LIVE = ["SUBMITTED", "INVITED", "LODGED"]
MASK_MID = 10
MAIN_VISAS = ["189", "190", "491SNR"]


def _counts(df: pd.DataFrame) -> pd.Series:
    return df["eoi_count"].where(~df["masked"], MASK_MID).fillna(0)


def _recent(name: str, visa, months: int) -> pd.DataFrame:
    df = load_table(name, visa=visa)
    keep = sorted(df["as_at_month"].unique())[-months:]
    df = df[df["as_at_month"].isin(keep) & df["eoi_status"].isin(LIVE)].copy()
    df["n"] = _counts(df)
    return df


def _rate(df: pd.DataFrame, by: list[str], min_live: int) -> pd.DataFrame:
    t = df.pivot_table(index=by, columns="eoi_status", values="n", aggfunc="sum", observed=True).reindex(columns=LIVE).fillna(0)
    t["live"] = t[LIVE].sum(axis=1)
    t["invited_or_lodged"] = t["INVITED"] + t["LODGED"]
    t["rate_%"] = (100 * t["invited_or_lodged"] / t["live"]).round(1)
    t = t[t["live"] >= min_live]
    return t[["live", "invited_or_lodged", "rate_%"]].astype({"live": int, "invited_or_lodged": int})


def period_label(months: int = 6) -> str:
    m = sorted(load_table("eoi_by_status")["as_at_month"].unique())[-months:]
    return f"{m[0].strftime('%b %Y')} to {m[-1].strftime('%b %Y')}"


def by_visa(months: int = 6) -> pd.DataFrame:
    df = _recent("eoi_by_status", ["189", "190", "491SNR", "491FSR"], months)
    return _rate(df, ["visa"], 0).sort_values("rate_%", ascending=False)


def by_points(visas=MAIN_VISAS, months: int = 6, min_live: int = 300) -> pd.DataFrame:
    """Points x visa table of invitation rates (%)."""
    df = _recent("eoi_by_points", list(visas), months)
    r = _rate(df, ["visa", "points"], min_live)
    return r["rate_%"].unstack("visa").reindex(columns=list(visas)).sort_index()


def points_thresholds(visas=MAIN_VISAS, months: int = 6, levels=(10, 25, 50)) -> pd.DataFrame:
    """Lowest points score at which the invitation rate reaches each level."""
    t = by_points(visas, months)
    rows = {}
    for v in t.columns:
        s = t[v].dropna()
        rows[v] = {f"{lvl}%+": (int(s[s >= lvl].index.min()) if (s >= lvl).any() else np.nan) for lvl in levels}
    return pd.DataFrame(rows).T.astype("Int64")


def by_state_points(visa: str, months: int = 6, min_live: int = 200) -> pd.DataFrame:
    """Points x state invitation rate (%) for 190 or 491SNR."""
    df = _recent("eoi_by_state_points", visa, months)
    r = _rate(df, ["nominated_state", "points"], min_live)
    return r["rate_%"].unstack("nominated_state").sort_index()


def by_state(visa: str, months: int = 6) -> pd.DataFrame:
    df = _recent("eoi_by_state", visa, months)
    return _rate(df, ["nominated_state"], 0).sort_values("rate_%", ascending=False)


FACTORS = {
    "eoi_by_english_test_score": ("english_test_score", "English test points"),
    "eoi_by_australian_study": ("australian_study", "Australian study"),
    "eoi_by_professional_year": ("professional_year", "Professional Year"),
    "eoi_by_partner_skills": ("partner_skills", "Partner points"),
    "eoi_by_specialist_education": ("specialist_education", "Specialist education (STEM)"),
    "eoi_by_regional_study": ("regional_study", "Regional study"),
    "eoi_by_community_language": ("community_language", "Community language (NAATI)"),
}


def by_factors(visas=MAIN_VISAS, months: int = 6) -> pd.DataFrame:
    """Long table: factor, value, visa, live, invited_or_lodged, rate_%."""
    out = []
    for table, (col, label) in FACTORS.items():
        df = _recent(table, list(visas), months)
        df[col] = df[col].astype(str)
        r = _rate(df, ["visa", col], 300).reset_index().rename(columns={col: "value"})
        r.insert(0, "factor", label)
        out.append(r)
    return pd.concat(out, ignore_index=True)


def factor_table(visas=MAIN_VISAS, months: int = 6) -> pd.DataFrame:
    f = by_factors(visas, months)
    return f.pivot_table(index=["factor", "value"], columns="visa", values="rate_%").reindex(columns=list(visas))


def by_occupation(visa, months: int = 6, min_live: int = 500) -> pd.DataFrame:
    df = _recent("eoi_by_occupation", visa, months)
    df = df[df["anzsco"] != ""]
    return _rate(df, ["anzsco", "occupation"], min_live).sort_values("rate_%", ascending=False)


def best_occupations(visas=MAIN_VISAS, months: int = 6, top: int = 15) -> dict[str, pd.DataFrame]:
    """Highest- and lowest-rate occupations per visa (big occupations only)."""
    res = {}
    for v in visas:
        o = by_occupation(v, months)
        res[v] = o
    return res
