# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib>=3.8", "numpy", "pandas", "pillow", "requests"]
# ///
"""Plot daily maximum temperature at Minneapolis-St. Paul for every year on record.

Data come from the NWS threaded record ("MSPthr 9") through the RCC-ACIS API.
Run from the repository root:

    uv run scripts/msp_tmax.py

Writes the full graphic, a compact homepage version, and ``_data/msp_tmax.yml``.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
from matplotlib import font_manager
from matplotlib.collections import LineCollection
from matplotlib.legend_handler import HandlerBase
from matplotlib.lines import Line2D
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "images"
CACHE = Path.home() / ".cache" / "msp-tmax"
STATION = "MSPthr 9"
SMOOTH_DAYS = 31
NORMAL_YEARS = (1991, 2020)

BG = "#062a4b"
GRID = "#1d4166"
TEXT = "#ffffff"
MUTED = "#a9b8c8"
NORMAL = "#d9dde2"
CMAP = plt.get_cmap("viridis")

FONTS = {
    "BebasNeue-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/bebasneue/BebasNeue-Regular.ttf",
    "LibreFranklin-Regular.ttf": "https://cdn.jsdelivr.net/fontsource/fonts/libre-franklin@latest/latin-400-normal.ttf",
    "LibreFranklin-Bold.ttf": "https://cdn.jsdelivr.net/fontsource/fonts/libre-franklin@latest/latin-700-normal.ttf",
}


class GradientHandle:
    pass


class GradientHandler(HandlerBase):
    def create_artists(self, legend, orig_handle, xdescent, ydescent, width, height, fontsize, trans):
        x = np.linspace(-xdescent, width - xdescent, 40)
        y = np.full_like(x, height / 2 - ydescent)
        points = np.column_stack([x, y]).reshape(-1, 1, 2)
        segments = np.concatenate([points[:-1], points[1:]], axis=1)
        lines = LineCollection(segments, colors=CMAP(np.linspace(0, 1, len(segments))), linewidths=6, transform=trans)
        return [lines]


def load_fonts() -> tuple[str, str]:
    CACHE.mkdir(parents=True, exist_ok=True)
    names = []
    for filename, url in FONTS.items():
        path = CACHE / filename
        if not path.exists():
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            path.write_bytes(response.content)
        font_manager.fontManager.addfont(path)
        names.append(font_manager.FontProperties(fname=path).get_name())
    return names[0], names[1]


def fetch_tmax() -> pd.Series:
    response = requests.post(
        "https://data.rcc-acis.org/StnData",
        json={"sid": STATION, "sdate": "por", "edate": "por", "elems": [{"name": "maxt"}]},
        timeout=120,
    )
    response.raise_for_status()
    rows = response.json()["data"]
    series = pd.Series(
        pd.to_numeric([value for _, value in rows], errors="coerce"),
        index=pd.to_datetime([day for day, _ in rows]),
        name="tmax_f",
    )
    return series.asfreq("D")


def day_index(day: pd.Timestamp) -> int:
    """Return the zero-based day on a 365-day calendar (Feb 29 is dropped)."""
    return pd.Timestamp(2001, day.month, day.day).day_of_year - 1


def by_year(tmax: pd.Series) -> tuple[pd.DataFrame, pd.Timestamp]:
    """Smooth the full series, then reshape it to one row per year on a 365-day axis."""
    last_obs = tmax.last_valid_index()
    smooth = tmax.interpolate(limit=3).rolling(SMOOTH_DAYS, center=True, min_periods=SMOOTH_DAYS // 2).mean()
    smooth = smooth[~((smooth.index.month == 2) & (smooth.index.day == 29))].loc[:last_obs]
    frame = pd.DataFrame(
        {
            "value": smooth.to_numpy(),
            "year": smooth.index.year,
            "doy": [day_index(day) for day in smooth.index],
        }
    )
    return frame.pivot(index="year", columns="doy", values="value"), last_obs


def ordinal(n: int) -> str:
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def year_to_date(tmax: pd.Series, table: pd.DataFrame, last_obs: pd.Timestamp) -> dict[str, object]:
    """Compare this year's raw daily highs, through ``last_obs``, with the smoothed normal and past years."""
    normal = table.loc[NORMAL_YEARS[0] : NORMAL_YEARS[1]].mean()
    raw = tmax.loc[:last_obs]
    raw = raw[~((raw.index.month == 2) & (raw.index.day == 29))]
    raw_table = pd.DataFrame(
        {"value": raw.to_numpy(), "year": raw.index.year, "doy": [day_index(day) for day in raw.index]}
    ).pivot(index="year", columns="doy", values="value")

    window = raw_table.loc[:, : day_index(last_obs)]
    current = window.loc[last_obs.year].dropna()
    # Rank only years with nearly complete records for the same calendar window.
    means = window[window.notna().mean(axis=1) >= 0.9].mean(axis=1)
    warmer = int((means > means.loc[last_obs.year]).sum())
    rank = warmer + 1 if warmer < len(means) / 2 else len(means) - warmer
    return {
        "anomaly_f": round(float((current - normal[current.index]).mean()), 1),
        "days_above": int((current > normal[current.index]).sum()),
        "days_observed": len(current),
        "rank_text": f"{ordinal(rank)} {'warmest' if warmer < len(means) / 2 else 'coolest'}",
        "year_complete": last_obs.month == 12 and last_obs.day == 31,
    }


def style_axis(ax: plt.Axes, compact: bool, tick_font: str) -> None:
    ax.set_ylim(-12, 95)
    month_starts = [pd.Timestamp(2001, m, 1).day_of_year - 1 for m in range(1, 13)]
    ax.set_xticks([start + 14 for start in month_starts])
    labels = [pd.Timestamp(2001, m, 1).strftime("%b").upper() for m in range(1, 13)]
    ax.set_xticklabels([label[0] for label in labels] if compact else labels)
    ticks = range(0, 91, 30 if compact else 15)
    ax.set_yticks(list(ticks))
    ax.set_yticklabels([f"{tick}°" for tick in ticks])
    ax.tick_params(length=0, colors=MUTED, labelsize=26 if compact else 22, pad=8)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontfamily(tick_font)
    ax.grid(axis="y", color=GRID, lw=1)
    for spine in ax.spines.values():
        spine.set_visible(False)


def draw(table: pd.DataFrame, last_obs: pd.Timestamp, compact: bool, title_font: str, body_font: str) -> plt.Figure:
    current = last_obs.year
    normal = table.loc[NORMAL_YEARS[0] : NORMAL_YEARS[1]].mean()
    history = table.drop(index=current)
    years = history.index.to_numpy()
    days = np.arange(365)

    fig = plt.figure(figsize=(8, 4.4) if compact else (13.66, 7.68), dpi=100, facecolor=BG)
    ax = fig.add_axes([0.08, 0.11, 0.9, 0.85] if compact else [0.06, 0.17, 0.88, 0.58], facecolor=BG)

    segments = [np.column_stack([days, history.loc[year].to_numpy()]) for year in years]
    colors = [CMAP((year - years.min()) / (years.max() - years.min())) for year in years]
    ax.add_collection(LineCollection(segments, colors=colors, linewidths=1.1 if compact else 0.9, alpha=0.55))
    ax.plot(days, normal, color=NORMAL, lw=4 if compact else 3.5, solid_capstyle="round")
    end = day_index(last_obs)
    ax.plot(days[: end + 1], table.loc[current, :end], color=TEXT, lw=5 if compact else 4.5, solid_capstyle="round")
    ax.set_xlim(-2, 366 if compact else 385)
    style_axis(ax, compact, title_font)

    if compact:
        return fig

    ax.annotate(
        last_obs.strftime("%b %-d"),
        (end, table.loc[current, end]),
        xytext=(12, 0),
        textcoords="offset points",
        va="center",
        color=TEXT,
        fontsize=16,
        fontweight="bold",
        fontfamily=body_font,
    )
    legend = ax.legend(
        handles=[Line2D([], [], color=TEXT, lw=4.5), Line2D([], [], color=NORMAL, lw=3.5), GradientHandle()],
        labels=[str(current), f"{NORMAL_YEARS[0]}–{NORMAL_YEARS[1]} normal", f"Other years since {years.min()}"],
        handler_map={GradientHandle: GradientHandler()},
        loc="lower center",
        facecolor="#0b3a63",
        edgecolor="#7fb2dd",
        framealpha=0.92,
        labelcolor=TEXT,
        prop={"family": body_font, "size": 14},
        handlelength=2.6,
        borderpad=0.8,
    )
    legend.get_frame().set_linewidth(1.2)

    fig.text(0.06, 0.865, "DAILY HIGH TEMPERATURE", color=TEXT, fontsize=54, fontfamily=title_font, va="bottom")
    fig.text(0.06, 0.8, "Minneapolis–St. Paul, Minnesota (°F)", color=MUTED, fontsize=22, fontfamily=body_font, va="bottom")
    fig.text(
        0.06,
        0.035,
        f"Daily maximum air temperature (°F), {SMOOTH_DAYS}-day centered average. Compared to the "
        f"{NORMAL_YEARS[0]}–{NORMAL_YEARS[1]} mean.\n"
        f"Source: NWS Minneapolis–St. Paul threaded record via RCC-ACIS ({STATION}). "
        f"Accessed: {dt.date.today():%-m/%-d/%Y}.",
        color=MUTED,
        fontsize=11,
        fontfamily=body_font,
        linespacing=1.6,
    )
    fig.text(0.94, 0.045, "NEIL SCHROEDER", color=MUTED, fontsize=20, fontfamily=title_font, ha="right")
    return fig


def save_webp(fig: plt.Figure, path: Path) -> None:
    png = path.with_suffix(".png")
    fig.savefig(png, facecolor=BG)
    plt.close(fig)
    Image.open(png).save(path, "WEBP", quality=85, method=6)
    png.unlink()


def main() -> None:
    title_font, body_font = load_fonts()
    tmax = fetch_tmax()
    table, last_obs = by_year(tmax)
    ytd = year_to_date(tmax, table, last_obs)
    save_webp(draw(table, last_obs, False, title_font, body_font), OUT_DIR / "msp-tmax.webp")
    save_webp(draw(table, last_obs, True, title_font, body_font), OUT_DIR / "msp-tmax-compact.webp")
    (ROOT / "_data" / "msp_tmax.yml").write_text(
        f"first_year: {table.index.min()}\n"
        f"last_date: {last_obs:%Y-%m-%d}\n"
        f"normal: {NORMAL_YEARS[0]}–{NORMAL_YEARS[1]}\n"
        f"smooth_days: {SMOOTH_DAYS}\n"
        f"station: {STATION}\n"
        f"anomaly_f: {ytd['anomaly_f']}\n"
        f"days_above: {ytd['days_above']}\n"
        f"days_observed: {ytd['days_observed']}\n"
        f"rank_text: {ytd['rank_text']}\n"
        f"year_complete: {str(ytd['year_complete']).lower()}\n",
        encoding="utf-8",
    )
    print(f"Plotted {table.index.min()} to {last_obs:%Y-%m-%d} in {OUT_DIR}")


if __name__ == "__main__":
    main()
