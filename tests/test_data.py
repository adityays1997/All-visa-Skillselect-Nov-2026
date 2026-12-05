import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from skillselect import VISA_CODES, analysis  # noqa: E402
from skillselect.load import list_tables, load_table  # noqa: E402


def test_all_tables_load():
    names = list_tables()
    assert len(names) == 15
    for name in names:
        df = load_table(name)
        assert not df.empty
        assert (df["eoi_count_lo"] <= df["eoi_count_hi"]).all()
        assert df["visa"].isin(VISA_CODES.values()).all()


def test_every_visa_present():
    df = load_table("eoi_by_status")
    assert set(df["visa"]) == set(VISA_CODES.values())
    assert df["as_at_month"].nunique() == 24


def test_masking_parsed():
    df = load_table("latest_occ_state_points")
    assert df["masked"].any()
    assert df.loc[df["masked"], "eoi_count"].isna().all()


@pytest.mark.parametrize("visa", ["189", "190", "491SNR", "491FSR"])
def test_points_reconcile_with_status_totals(visa):
    """Each EOI has one points score, so points totals must bracket the status totals."""
    totals = load_table("eoi_by_status", visa=visa).set_index(["as_at_month", "eoi_status"])["eoi_count"]
    pts = load_table("eoi_by_points", visa=visa)
    g = pts.groupby(["as_at_month", "eoi_status"], observed=True)
    joined = totals.to_frame("total").join(g["eoi_count_lo"].sum().rename("lo")).join(
        g["eoi_count_hi"].sum().rename("hi")).dropna()
    assert len(joined) > 50
    assert ((joined["lo"] <= joined["total"]) & (joined["total"] <= joined["hi"])).all()


def test_filter_by_visa():
    df = load_table("eoi_by_state", visa=["190", "491SNR"])
    assert set(df["visa"]) == {"190", "491SNR"}
    with pytest.raises(ValueError):
        load_table("eoi_by_state", visa="999")


def test_occupation_codes():
    df = load_table("eoi_by_occupation", visa=["189", "190", "491SNR", "491FSR"])
    coded = df["anzsco"].ne("")
    assert coded.mean() > 0.99
    assert df.loc[coded, "anzsco"].str.fullmatch(r"\d{6}").all()
    assert set(df.loc[~coded, "occupation"]) <= {"None Provided", "N/A"}


def test_analysis_runs():
    assert not analysis.overview().empty
    assert list(analysis.pool_trend().columns) == ["189", "190", "491SNR", "491FSR"]
    assert not analysis.invited_points_by_state("190").empty


def test_chances():
    from skillselect import chances

    v = chances.by_visa()
    assert v["rate_%"].between(0, 100).all()
    pts = chances.by_points()
    assert list(pts.columns) == ["189", "190", "491SNR"]
    f = chances.factor_table()
    assert ("Regional study", "Y") in f.index  # -1 flags relabelled to Y
    o = chances.by_occupation("190")
    assert (o["live"] >= 500).all() and o["rate_%"].between(0, 100).all()
