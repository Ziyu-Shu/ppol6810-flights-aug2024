"""Shared data loading and chart styling for the HW4 site.

Every chart reads the CSVs exported from the HW4 SQL queries (one folder up),
so the site shows exactly what the submitted queries returned.
"""
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

# Embed plotly.js in the page so charts render without a CDN.
pio.renderers.default = "notebook"

DATA_DIR = Path(__file__).resolve().parent.parent
PREFIX = "hw4_shu_ziyu_zs381_problem"

# Validated categorical palette (light surface), fixed order.
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
RED = "#ec4647"
GRAY = "#b5b5b5"
TEXT, TEXT_2, GRID = "#191919", "#666666", "#e6e6e6"

PLOTLY_CONFIG = {"displayModeBar": False, "responsive": True, "scrollZoom": False}


def load(problem: str) -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / f"{PREFIX}{problem}.csv")


def short_airline(name: str) -> str:
    """'American Airlines Inc.: AA' -> 'American Airlines (AA)'."""
    full, _, code = name.rpartition(": ")
    for suffix in (" Inc.", " Co.", " Lines"):
        full = full.replace(suffix, "")
    return f"{full} ({code})"


def short_airport(name: str) -> str:
    """'Reno, NV: Reno/Tahoe International' -> 'Reno/Tahoe International (Reno, NV)'."""
    city, _, airport = name.partition(": ")
    return f"{airport} ({city})" if airport else name


def style(fig: go.Figure, height: int = 420, **layout) -> go.Figure:
    base = dict(
        height=height,
        template="none",
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif",
                  size=13, color=TEXT),
        margin=dict(l=10, r=20, t=10, b=40),
        hoverlabel=dict(bgcolor="white", bordercolor=GRID, font_color=TEXT),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
    )
    base.update(layout)
    fig.update_layout(**base)
    fig.update_xaxes(showgrid=False, linecolor=GRID, tickfont_color=TEXT_2,
                     title_font_color=TEXT_2, zeroline=False, automargin=True)
    fig.update_yaxes(gridcolor=GRID, linecolor=GRID, tickfont_color=TEXT_2,
                     title_font_color=TEXT_2, zeroline=False, automargin=True)
    return fig


def show(fig: go.Figure) -> None:
    fig.show(config=PLOTLY_CONFIG)
