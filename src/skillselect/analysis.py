"""Analyses that work for any visa in the dataset.

SkillSelect reports month-end snapshots. ``INVITED`` is how many EOIs were in
invited status on the last day of the month, not how many invitations were
issued that month.
"""

from __future__ import annotations

import pandas as pd

from .load import SKILLED, latest_month, load_table


def _pivot(df, index, value="eoi_count_lo"):
    return (df.pivot_table(index=index, columns="eoi_status", values=value, aggfunc="sum", observed=False)
            .fillna(0).astype(int))


def overview(month: pd.Period | None = None) -> pd.DataFrame:
    """Every visa x status for one month (default latest). Hidden cells count as 1."""
    df = load_table("eoi_by_status")
    month = month or latest_month(df)
    out = _pivot(df[df["as_at_month"] == month], ["visa", "visa_type"])
    return out.sort_values("SUBMITTED", ascending=False)


def status_trend(visa: str) -> pd.DataFrame:
    """Months x status for one visa."""
    df = load_table("eoi_by_status", visa=visa)
    return (df.pivot_table(index="as_at_month", columns="eoi_status", values="eoi_count",
                           aggfunc="first", dropna=False, observed=False).sort_index().astype("Int64"))


def pool_trend(visas: list[str] = SKILLED, status: str = "SUBMITTED") -> pd.DataFrame:
    """Months x visa for one status (default: the waiting pool)."""
    df = load_table("eoi_by_status", visa=visas)
    df = df[df["eoi_status"] == status]
    return df.pivot_table(index="as_at_month", columns="visa", values="eoi_count", aggfunc="first").sort_index()[visas]


def state_snapshot(visa: str, month: pd.Period | None = None) -> pd.DataFrame:
    """Per nominated state for one visa and month (state-nominated visas only)."""
    df = load_table("eoi_by_state", visa=visa)
    month = month or latest_month(df)
    out = _pivot(df[df["as_at_month"] == month], "nominated_state")
    out["invited_share_%"] = (100 * out["INVITED"] / (out["INVITED"] + out["SUBMITTED"]).where(lambda s: s > 0)).round(1)
    return out.sort_values("SUBMITTED", ascending=False)


def points_distribution(visa: str, month: pd.Period | None = None) -> pd.DataFrame:
    df = load_table("eoi_by_points", visa=visa)
    month = month or latest_month(df)
    return _pivot(df[df["as_at_month"] == month], "points").sort_index()


def invited_points_share(visas: list[str] = ("189", "190", "491SNR"), month: pd.Period | None = None) -> pd.DataFrame:
    """Points x visa: % of each visa's INVITED EOIs at each score."""
    df = load_table("eoi_by_points", visa=list(visas))
    month = month or latest_month(df)
    inv = df[(df["as_at_month"] == month) & (df["eoi_status"] == "INVITED")]
    t = inv.pivot_table(index="points", columns="visa", values="eoi_count_lo", aggfunc="sum").fillna(0)
    return (100 * t / t.sum()).round(1)[list(visas)]


def invited_points_by_state(visa: str, month: pd.Period | None = None) -> pd.DataFrame:
    """Lowest / median / highest points among INVITED EOIs, per state.

    A hidden ("<20") cell still proves at least one EOI exists at that score,
    so the minimum is reliable even when counts are hidden.
    """
    df = load_table("eoi_by_state_points", visa=visa)
    month = month or latest_month(df)
    inv = df[(df["as_at_month"] == month) & (df["eoi_status"] == "INVITED")]
    rows = []
    for state, g in inv.groupby("nominated_state"):
        w = g["eoi_count_lo"].astype(int)
        rows.append({
            "nominated_state": state,
            "min_points": int(g["points"].min()),
            "median_points_approx": float(g["points"].repeat(w).median()),
            "max_points": int(g["points"].max()),
            "invited_eois_lower_bound": int(w.sum()),
        })
    return pd.DataFrame(rows).set_index("nominated_state").sort_values("min_points")


def min_invited_points(visas: list[str] = SKILLED) -> pd.DataFrame:
    """Months x visa: lowest points score with any EOI in INVITED status."""
    df = load_table("eoi_by_points", visa=visas)
    inv = df[(df["eoi_status"] == "INVITED") & df["points"].notna()]
    return inv.groupby(["as_at_month", "visa"])["points"].min().unstack()[visas]


def occupation_snapshot(visa: str | list[str] = SKILLED, month: pd.Period | None = None, top: int | None = 25) -> pd.DataFrame:
    """Per occupation: counts by status for one month, summed over the chosen visas."""
    df = load_table("eoi_by_occupation", visa=visa)
    month = month or latest_month(df)
    out = _pivot(df[df["as_at_month"] == month], ["anzsco", "occupation"])
    out["invited_share_%"] = (100 * out["INVITED"] / (out["INVITED"] + out["SUBMITTED"]).where(lambda s: s > 0)).round(1)
    out = out.sort_values("SUBMITTED", ascending=False)
    return out.head(top) if top else out


def occupation_by_visa(anzsco: str, month: pd.Period | None = None) -> pd.DataFrame:
    """One occupation, latest month: visa x status."""
    df = load_table("eoi_by_occupation")
    df = df[df["anzsco"] == str(anzsco)]
    if df.empty:
        raise ValueError(f"No rows for ANZSCO {anzsco}")
    month = month or latest_month(df)
    return (df[df["as_at_month"] == month]
            .pivot_table(index="visa", columns="eoi_status", values="eoi_count", aggfunc="first", observed=False)
            .astype("Int64"))


def occupation_trend(anzsco: str, visa: str) -> pd.DataFrame:
    df = load_table("eoi_by_occupation", visa=visa)
    g = df[df["anzsco"] == str(anzsco)]
    if g.empty:
        raise ValueError(f"No rows for ANZSCO {anzsco} under visa {visa}")
    return (g.pivot_table(index="as_at_month", columns="eoi_status", values="eoi_count",
                          aggfunc="first", dropna=False, observed=False).sort_index().astype("Int64"))


def lookup(anzsco: str, visa: str, state: str | None = None) -> pd.DataFrame:
    """Latest-month points x status for one occupation and visa (optionally one state)."""
    df = load_table("latest_occ_state_points", visa=visa)
    g = df[df["anzsco"] == str(anzsco)]
    if state:
        g = g[g["nominated_state"] == state.upper()]
    if g.empty:
        raise ValueError("No matching rows")
    return _pivot(g, "points").sort_index()
