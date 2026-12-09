"""Data access for the public web app.

The deployed version reads compact Parquet snapshots exported from the project's
PostgreSQL tables (artists, monthly growth, priority scores) and MongoDB metadata
(genres, tags), so it can run on Streamlit Community Cloud without database servers.
"""
import json
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

DATA = Path(__file__).parent / "data"
MONTH_LABELS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"]
COMPONENTS = {
    "recent_listener_growth_pct_score": "Listener growth, Jun→Sep (30%)",
    "recent_share_growth_pp_score": "Listener share growth (25%)",
    "recent_listening_growth_pct_score": "Adjusted listening growth (20%)",
    "growth_consistency_score": "Growth consistency (15%)",
    "sept_listeners_score": "September audience size (10%)",
}


def fold(text):
    """Lowercase and strip accents, so 'adela' matches 'ADÉLA'."""
    return unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()


def split_list(value):
    return [x for x in (value or "").split("|") if x]


@st.cache_resource
def load():
    artists = pd.read_parquet(DATA / "artists.parquet")
    artists["genre_list"] = artists["genres"].map(split_list)
    artists["tag_list"] = artists["tags"].map(split_list)
    artists["name_key"] = artists["artist_name"].map(fold)
    artists = artists.set_index("aid", drop=False)
    growth = pd.read_parquet(DATA / "growth.parquet")  # sorted by aid, month
    meta = json.loads((DATA / "meta.json").read_text())
    return artists, growth, growth["aid"].to_numpy(), meta


def artists():
    return load()[0]


def meta():
    return load()[3]


def shortlist():
    a = artists()
    return a[a["priority_rank"].notna()].sort_values("priority_rank")


def label(row):
    rank = f"Rank #{int(row['priority_rank'])}" if pd.notna(row["priority_rank"]) else "not shortlisted"
    return f"{row['artist_name']}  ·  {row['country'] or '—'}  ·  {rank}"


def search(keyword, country=None, limit=20):
    a = artists()
    key = fold(keyword.strip())
    if not key:
        return a.iloc[0:0]
    hits = a[a["name_key"].str.contains(key, regex=False)]
    if country:
        hits = hits[hits["country"] == country]
    exact = hits["name_key"] == key
    hits = hits.assign(_exact=~exact, _rank=hits["priority_rank"].fillna(1e9))
    return hits.sort_values(["_exact", "_rank", "artist_name"]).head(limit)


def growth(aid):
    _, g, aids, _ = load()
    lo, hi = np.searchsorted(aids, [aid, aid + 1])
    df = g.iloc[lo:hi].copy()
    df["month_label"] = df["month"].map(lambda m: MONTH_LABELS[m - 1])
    return df.reset_index(drop=True)


def rankings(continents=None, countries=None, genre=None):
    s = shortlist()
    if continents:
        s = s[s["continent"].isin(continents)]
    if countries:
        s = s[s["country_name"].isin(countries)]
    if genre:
        s = s[s["genre_list"].map(lambda gl: genre in gl)]
    return s


def country_stats(continent=None):
    s = shortlist()
    if continent:
        s = s[s["continent"] == continent]
    s = s[s["iso3"].notna()]
    out = (s.groupby(["iso3", "country_name", "continent"])
             .agg(artists=("aid", "size"), avg_score=("marketing_priority_score", "mean"),
                  top_artist=("artist_name", "first"), best_rank=("priority_rank", "min"))
             .reset_index().sort_values("artists", ascending=False))
    return out


def genre_stats(min_artists=3):
    s = shortlist()[["aid", "genre_list", "marketing_priority_score", "recent_listener_growth_pct"]].explode("genre_list")
    s = s.dropna(subset=["genre_list"])
    out = (s.groupby("genre_list")
             .agg(artists=("aid", "size"), avg_score=("marketing_priority_score", "mean"),
                  median_growth=("recent_listener_growth_pct", "median"))
             .reset_index().rename(columns={"genre_list": "genre"}))
    return out[out["artists"] >= min_artists].sort_values(["artists", "avg_score"], ascending=False)


def catalog_genre_count(genre):
    return int(artists()["genre_list"].map(lambda gl: genre in gl).sum())


def shortlist_rules(g):
    """Re-check the pipeline's six shortlist rules for one artist."""
    by = g.set_index("month")

    def v(month, col):
        return by[col].get(month) if month in by.index else None

    jun_l, sep_l = v(6, "unique_listeners"), v(9, "unique_listeners")
    jun_s, sep_s = v(6, "listener_share"), v(9, "listener_share")
    jun_p = v(6, "adjusted_listens")
    active = int((g["adjusted_listens"].fillna(0) > 0).sum())
    fmt = lambda x: "—" if x is None or pd.isna(x) else f"{x:,.0f}"
    return [
        ("June listeners ≥ 10", jun_l is not None and jun_l >= 10, fmt(jun_l)),
        ("September listeners ≥ 30", sep_l is not None and sep_l >= 30, fmt(sep_l)),
        ("Active in at least 4 of 9 months", active >= 4, f"{active} months"),
        ("Listeners grew from June to September", None not in (jun_l, sep_l) and sep_l > jun_l, f"{fmt(jun_l)} → {fmt(sep_l)}"),
        ("Listener share grew from June to September", None not in (jun_s, sep_s) and sep_s > jun_s,
         f"{jun_s:.3%} → {sep_s:.3%}" if None not in (jun_s, sep_s) else "—"),
        ("Had listens in June", jun_p is not None and jun_p > 0, fmt(jun_p)),
    ]
