"""Charts for the README and report (matplotlib, PNG)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mticker  # noqa: E402
import numpy as np  # noqa: E402

from . import analysis  # noqa: E402
from .load import load_table  # noqa: E402

# one fixed colour per visa so it's the same in every chart
VISA_COLOURS = {"189": "#257de0", "190": "#f47230", "491SNR": "#00b894", "491FSR": "#f2a600"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
SOURCE = "Source: Australian Government Department of Home Affairs, SkillSelect EOI data (CC BY 3.0 AU). Counts are EOIs, not people."

plt.rcParams.update({
    "figure.dpi": 150, "savefig.dpi": 150, "font.size": 9.5,
    "axes.edgecolor": GRID, "axes.labelcolor": TEXT2, "axes.titleweight": "bold",
    "axes.titlesize": 11.5, "axes.titlelocation": "left", "axes.titlecolor": TEXT,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "legend.frameon": False,
})

THOUSANDS = mticker.FuncFormatter(
    lambda v, _: (f"{v/1000:,.1f}".rstrip("0").rstrip(".") + "k") if v >= 1000 else f"{v:,.0f}")


def _finish(fig, out: Path, bottom=0.16):
    fig.text(0.01, 0.01, SOURCE, fontsize=7, color=TEXT2)
    fig.subplots_adjust(bottom=bottom)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return out


def _month_label():
    return load_table("eoi_by_status")["as_at_month"].max().strftime("%b %Y")


def pool_trend(out: Path):
    t = analysis.pool_trend()
    x = t.index.to_timestamp()
    fig, ax = plt.subplots(figsize=(8, 4))
    for visa in t.columns:
        ax.plot(x, t[visa], color=VISA_COLOURS[visa], lw=2, label=visa)
        ax.annotate(f"{visa}  {t[visa].iloc[-1]:,.0f}", (x[-1], t[visa].iloc[-1]), xytext=(6, 0),
                    textcoords="offset points", va="center", color=TEXT, fontsize=8.5)
    ax.yaxis.set_major_formatter(THOUSANDS)
    ax.set_ylim(0, None)
    ax.legend(loc="upper left", title="Visa")
    ax.set_title("EOIs waiting in the pool (SUBMITTED), skilled visas")
    return _finish(fig, out)


def invited_now(out: Path):
    o = analysis.overview().loc[["189", "190", "491SNR", "491FSR"]]
    o = o.droplevel("visa_type")
    fig, ax = plt.subplots(figsize=(8, 3.2))
    y = np.arange(len(o))[::-1]
    ax.barh(y, o["INVITED"], color=[VISA_COLOURS[v] for v in o.index], height=0.6)
    ax.set_yticks(y, o.index)
    ax.grid(axis="y", visible=False)
    for yi, v, pool in zip(y, o["INVITED"], o["SUBMITTED"]):
        ax.text(v, yi, f" {v:,.0f} invited  (pool {pool:,.0f})", va="center", fontsize=8.5, color=TEXT)
    ax.set_xlim(0, o["INVITED"].max() * 1.45)
    ax.xaxis.set_major_formatter(THOUSANDS)
    ax.set_title(f"EOIs in INVITED status at the end of {_month_label()}")
    return _finish(fig, out, bottom=0.2)


def invited_points(out: Path):
    s = analysis.invited_points_share()
    s = s.loc[(s.index >= 60) & (s.index <= 115)]
    fig, ax = plt.subplots(figsize=(8, 4))
    for visa in s.columns:
        ax.plot(s.index, s[visa], color=VISA_COLOURS[visa], lw=2, marker="o", ms=4, label=visa)
    ax.set_xticks(s.index)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_xlabel("Points score")
    ax.legend(loc="upper right", title="Visa")
    ax.set_title(f"Points of EOIs in INVITED status, {_month_label()} (share of each visa)")
    return _finish(fig, out, bottom=0.2)


def state_pools(out: Path):
    a = analysis.state_snapshot("190")["SUBMITTED"]
    b = analysis.state_snapshot("491SNR")["SUBMITTED"]
    order = (a + b).sort_values().index
    y = np.arange(len(order))
    h = 0.38
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.barh(y + h / 2 + 0.02, a[order], height=h, color=VISA_COLOURS["190"], label="190")
    ax.barh(y - h / 2 - 0.02, b[order], height=h, color=VISA_COLOURS["491SNR"], label="491SNR")
    ax.set_yticks(y, order)
    ax.xaxis.set_major_formatter(THOUSANDS)
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right", title="Visa")
    ax.set_title(f"Pool by nominated state, {_month_label()} (SUBMITTED EOIs)")
    fig.text(0.01, 0.045, "One EOI can nominate more than one state, so states add up to more than the total.",
             fontsize=7.5, color=TEXT2)
    return _finish(fig, out, bottom=0.2)


def top_occupations(out: Path, n: int = 15):
    df = load_table("eoi_by_occupation", visa=["189", "190", "491SNR"])
    df = df[(df["as_at_month"] == df["as_at_month"].max()) & (df["eoi_status"] == "SUBMITTED")]
    t = df.pivot_table(index=["anzsco", "occupation"], columns="visa", values="eoi_count_lo", aggfunc="sum").fillna(0)
    t = t.loc[t.sum(axis=1).sort_values(ascending=False).index[:n]].iloc[::-1]
    labels = [f"{occ} ({code})" for code, occ in t.index]
    fig, ax = plt.subplots(figsize=(8, 5.5))
    left = np.zeros(len(t))
    for visa in ["189", "190", "491SNR"]:
        ax.barh(labels, t[visa], left=left, color=VISA_COLOURS[visa], height=0.7, label=visa,
                edgecolor="white", linewidth=1)
        left += t[visa].to_numpy()
    for i, v in enumerate(left):
        ax.text(v, i, f" {v:,.0f}", va="center", fontsize=8, color=TEXT)
    ax.xaxis.set_major_formatter(THOUSANDS)
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right", title="Visa")
    ax.set_title(f"Top {n} occupations in the pool, {_month_label()} (SUBMITTED EOIs)")
    return _finish(fig, out, bottom=0.12)


ALL = {
    "pool_trend.png": pool_trend,
    "invited_now.png": invited_now,
    "invited_points.png": invited_points,
    "state_pools.png": state_pools,
    "top_occupations.png": top_occupations,
}


# ---------------------------------------------------------------------------
# Invitation chances
# ---------------------------------------------------------------------------
from . import chances  # noqa: E402

RATE_NOTE = ("Invitation rate = (INVITED + LODGED) / (SUBMITTED + INVITED + LODGED), pooled over "
             "{period}. A comparison between groups, not anyone's personal odds.")


def _rate_note(fig, y=0.045):
    fig.text(0.01, y, RATE_NOTE.format(period=chances.period_label()), fontsize=7.5, color=TEXT2)


def chance_by_points(out: Path):
    t = chances.by_points().loc[60:115]
    fig, ax = plt.subplots(figsize=(8, 4))
    for visa in t.columns:
        s = t[visa].dropna()
        ax.plot(s.index, s, color=VISA_COLOURS[visa], lw=2, marker="o", ms=4, label=visa)
    ax.set_xticks(t.index)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_ylim(0, None)
    ax.set_xlabel("Points score")
    ax.legend(loc="upper left", title="Visa")
    ax.set_title("Invitation rate by points score")
    _rate_note(fig)
    return _finish(fig, out, bottom=0.22)


def chance_by_state(out: Path):
    a = chances.by_state("190")["rate_%"]
    b = chances.by_state("491SNR")["rate_%"]
    order = a.sort_values().index
    y = np.arange(len(order))
    h = 0.38
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.barh(y + h / 2 + 0.02, a[order], height=h, color=VISA_COLOURS["190"], label="190")
    ax.barh(y - h / 2 - 0.02, b[order], height=h, color=VISA_COLOURS["491SNR"], label="491SNR")
    for yi, v in zip(y, a[order]):
        ax.text(v, yi + h / 2 + 0.02, f" {v:.1f}%", va="center", fontsize=7.5, color=TEXT)
    for yi, v in zip(y, b[order]):
        ax.text(v, yi - h / 2 - 0.02, f" {v:.1f}%", va="center", fontsize=7.5, color=TEXT)
    ax.set_yticks(y, order)
    ax.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right", title="Visa")
    ax.set_title("Invitation rate by nominated state")
    _rate_note(fig)
    return _finish(fig, out, bottom=0.2)


def chance_factors(out: Path):
    f = chances.factor_table()
    factors = [("English test points", "20", "0", "Superior English (20) vs none (0)"),
               ("Specialist education (STEM)", "Y", "N", "Specialist STEM degree"),
               ("Regional study", "Y", "N", "Regional study"),
               ("Australian study", "Y", "N", "Australian study"),
               ("Partner points", "10", "0", "Partner points 10 vs 0"),
               ("Community language (NAATI)", "Y", "N", "NAATI community language"),
               ("Professional Year", "Y", "N", "Professional Year")]
    fig, axes = plt.subplots(1, 3, figsize=(9.5, 4), sharey=True)
    for ax, visa in zip(axes, ["189", "190", "491SNR"]):
        y = np.arange(len(factors))[::-1]
        no = [f.loc[(k, n), visa] for k, yes, n, _ in factors]
        yes = [f.loc[(k, yv), visa] for k, yv, n, _ in factors]
        ax.hlines(y, no, yes, color=GRID, lw=2)
        ax.scatter(no, y, s=40, color="#a0a0a0", zorder=3, label="Without", edgecolor="white", linewidth=1.2)
        ax.scatter(yes, y, s=40, color=VISA_COLOURS[visa], zorder=3, label="With", edgecolor="white", linewidth=1.2)
        ax.set_title(visa, loc="center", fontsize=10.5)
        ax.xaxis.set_major_locator(mticker.MaxNLocator(5, steps=[1, 2, 5, 10]))
        ax.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
        ax.set_xlim(0, None)
        ax.grid(axis="y", visible=False)
    handles, _ = axes[0].get_legend_handles_labels()
    fig.legend(handles, ["Without", "With"], loc="upper right", ncol=2, fontsize=8, bbox_to_anchor=(0.99, 1.0))
    axes[0].set_yticks(np.arange(len(factors))[::-1], [lbl for *_, lbl in factors])
    fig.suptitle("Invitation rate with and without each points factor", x=0.01, ha="left",
                 fontweight="bold", fontsize=11.5, color=TEXT)
    _rate_note(fig, y=0.06)
    return _finish(fig, out, bottom=0.2)


def chance_occupations(out: Path, visa: str = "190", n: int = 15):
    o = chances.by_occupation(visa).head(n).iloc[::-1]
    labels = [f"{occ} ({code})" for code, occ in o.index]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(labels, o["rate_%"], color=VISA_COLOURS[visa], height=0.7)
    for i, (r, live) in enumerate(zip(o["rate_%"], o["live"])):
        ax.text(r, i, f" {r:.0f}%", va="center", fontsize=8, color=TEXT)
    ax.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.grid(axis="y", visible=False)
    ax.set_title(f"{visa}: occupations with the highest invitation rate (500+ live EOIs)")
    _rate_note(fig, y=0.035)
    return _finish(fig, out, bottom=0.14)


ALL.update({
    "chance_by_points.png": chance_by_points,
    "chance_by_state.png": chance_by_state,
    "chance_factors.png": chance_factors,
    "chance_occupations_190.png": chance_occupations,
    "chance_occupations_189.png": lambda out: chance_occupations(out, "189"),
})
