"""Load the raw SkillSelect CSVs into tidy pandas DataFrames.

Every raw table has ``as_at_month``, ``visa_type``, ``eoi_status``, some
breakdown columns and ``eoi_count``. SkillSelect hides small cells, so
``eoi_count`` is either a whole number or the text ``"<20"``. On load you get:

* ``eoi_count``    numeric, empty where the cell was hidden
* ``masked``       True where the source showed ``"<20"``
* ``eoi_count_lo`` / ``eoi_count_hi``  safe bounds for sums (hidden cells = 1 / 19)
* ``visa``         short code, e.g. ``190``, ``491SNR``, ``188BI``
* ``subclass``     the three-digit subclass, e.g. ``491``
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = ROOT / "data" / "raw"

STATUS_ORDER = ["SUBMITTED", "INVITED", "LODGED", "HOLD", "CLOSED"]
MASK_TOKEN = "<20"

# Short codes used throughout the project
VISA_CODES = {
    "189PTS Points-Tested Stream": "189",
    "190SAS Skilled Australian Sponsored": "190",
    "491SNR State or Territory Nominated - Regional": "491SNR",
    "491FSR Family Sponsored - Regional": "491FSR",
    "188BI Business Innovation": "188BI",
    "188INV Investor": "188INV",
    "188SIG Significant Investor": "188SIG",
    "188EV Entrepreneur": "188EV",
    "132SBH Significant Business History": "132SBH",
}
SKILLED = ["189", "190", "491SNR", "491FSR"]
BUSINESS = ["188BI", "188INV", "188SIG", "188EV", "132SBH"]


def list_tables() -> list[str]:
    return sorted(p.stem for p in DATA_RAW.glob("*.csv"))


def _clean(df: pd.DataFrame) -> pd.DataFrame:
    raw = df["eoi_count"].astype(str).str.strip()
    df["masked"] = raw.eq(MASK_TOKEN)
    df["eoi_count"] = pd.to_numeric(raw.where(~df["masked"]), errors="coerce")
    df["eoi_count_lo"] = df["eoi_count"].where(~df["masked"], 1)
    df["eoi_count_hi"] = df["eoi_count"].where(~df["masked"], 19)

    if "visa_type" in df:
        df.insert(df.columns.get_loc("visa_type"), "visa", df["visa_type"].map(VISA_CODES).fillna(df["visa_type"].str.split().str[0]))
        df.insert(df.columns.get_loc("visa_type"), "subclass", df["visa"].str[:3])
    if "as_at_month" in df:
        df["as_at_month"] = pd.to_datetime(df["as_at_month"], format="%m/%Y").dt.to_period("M")
    if "month_submitted" in df:
        df["month_submitted"] = pd.to_datetime(df["month_submitted"], format="%d/%m/%Y").dt.to_period("M")
    if "eoi_status" in df:
        df["eoi_status"] = pd.Categorical(df["eoi_status"], categories=STATUS_ORDER, ordered=True)
    # Yes/no flags: the dashboard stores "yes" as -1 (Qlik's true) for most of them
    for col in ("professional_year", "specialist_education", "regional_study", "community_language", "australian_study"):
        if col in df:
            df[col] = df[col].replace({"-1": "Y"})
    for col in ("points", "english_test_score", "partner_skills"):
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
    for col, code_name in (("occupation", "anzsco"), ("occupation_group", "anzsco_unit_group")):
        if col in df:
            # Business visas have no occupation ("N/A"); a few EOIs say "None Provided"
            has_code = df[col].str.match(r"^\d+ ")
            parts = df[col].str.split(" ", n=1, expand=True)
            df.insert(df.columns.get_loc(col), code_name, parts[0].where(has_code, ""))
            df[col] = parts[1].where(has_code, df[col])
    return df


def load_table(name: str, visa: str | list[str] | None = None) -> pd.DataFrame:
    """Load a raw table, optionally filtered to one or more visas.

    >>> load_table("eoi_by_state", visa="190")
    >>> load_table("eoi_by_points", visa=["189", "190", "491SNR"])
    """
    path = DATA_RAW / f"{name}.csv"
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Available: {', '.join(list_tables())}")
    df = _clean(pd.read_csv(path, dtype=str, keep_default_na=False))
    if visa is not None:
        visas = [visa] if isinstance(visa, str) else list(visa)
        unknown = set(visas) - set(df["visa"].unique()) - set(VISA_CODES.values())
        if unknown:
            raise ValueError(f"Unknown visa code(s) {sorted(unknown)}. Use one of {list(VISA_CODES.values())}")
        df = df[df["visa"].isin(visas)].copy()
    return df


def latest_month(df: pd.DataFrame) -> pd.Period:
    return df["as_at_month"].max()
