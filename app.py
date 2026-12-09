"""Music Investment Intelligence: public web app.

APAN 5400 Group 5 term project. Find artists whose audience is growing, explore them by
region and genre, and compare them side by side.

Run locally:  streamlit run app.py
"""
from html import escape

import altair as alt
import pandas as pd
import plotly.express as px
import streamlit as st

import data_access as da
from style import CSS

st.set_page_config(page_title="Music Investment Intelligence", page_icon="🎧", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)

ACCENT, ACCENT_2, NEGATIVE, MUTED = "#5EEAD4", "#38BDF8", "#FB7185", "#7C8A9C"
GRID = "rgba(255,255,255,0.06)"
SERIES = ["#5EEAD4", "#38BDF8", "#A78BFA", "#FBBF24"]
MONO = "JetBrains Mono, ui-monospace, monospace"
SANS = "Inter, sans-serif"


# ---------- Small helpers ----------

def html(markup):
    st.markdown(markup, unsafe_allow_html=True)


def chips(items, kind=""):
    if not items:
        return '<span class="empty">None recorded</span>'
    return "".join(f'<span class="chip {kind}" style="animation-delay:{0.25 + n * 0.05:.2f}s">{escape(str(i))}</span>'
                   for n, i in enumerate(items))


def countup(n):
    groups = f"{int(n):,}".split(",")
    parts = [f'<span class="cu" style="--t:{int(groups[0])}"></span>']
    parts += [f'<span class="cu p3" style="--t:{int(g)}"></span>' for g in groups[1:]]
    return ",".join(parts)


def kpi(label, value_html, sub, delay=0.0):
    return (f'<div class="glass kpi rise" style="animation-delay:{delay}s"><div class="label">{label}</div>'
            f'<div class="kval">{value_html}</div><div class="ksub">{sub}</div></div>')


def section(num, title, desc=""):
    html(f'<div class="sec"><span class="n">{num}</span><span class="t">{title}</span><span class="d">{desc}</span></div>')


def num(value, fmt="{:,.0f}"):
    return "—" if value is None or pd.isna(value) else fmt.format(value)


def style(chart, height=260):
    return (chart.properties(height=height, background="transparent")
            .configure_view(strokeWidth=0)
            .configure_axis(labelColor=MUTED, titleColor=MUTED, gridColor=GRID, domain=False, tickColor=GRID,
                            labelFont=MONO, titleFont=SANS, labelFontSize=10.5, titleFontSize=11, titlePadding=10)
            .configure_legend(labelColor="#CBD5E1", titleColor=MUTED, labelFont=SANS, titleFont=SANS, orient="top"))


def ranking_table(df, height=None):
    cols = ["priority_rank", "artist_name", "country_name", "genres", "marketing_priority_score",
            "avg_monthly_listeners", "recent_listener_growth_pct"]
    st.dataframe(
        df[cols].assign(genres=df["genre_list"].map(lambda g: ", ".join(g[:3]))),
        hide_index=True, width="stretch", height=height or min(38 * len(df) + 40, 560),
        column_config={
            "priority_rank": st.column_config.NumberColumn("Rank", format="%d"),
            "artist_name": st.column_config.TextColumn("Artist"),
            "country_name": st.column_config.TextColumn("Country"),
            "genres": st.column_config.TextColumn("Top genres"),
            "marketing_priority_score": st.column_config.ProgressColumn("Priority score", min_value=0, max_value=100, format="%.2f"),
            "avg_monthly_listeners": st.column_config.NumberColumn("Avg listeners", format="%.0f"),
            "recent_listener_growth_pct": st.column_config.NumberColumn("Growth Jun→Sep %", format="%.0f"),
        })


# ---------- Data ----------

A = da.artists()
META = da.meta()
SHORT = da.shortlist()
CONTINENTS = ["North America", "Europe", "Asia", "Oceania", "South America", "Africa"]


# ---------- Nav + hero ----------

html("""
<div class="nav rise">
  <div class="brand"><span class="mark"><i></i><i></i><i></i><i></i></span>Music Investment Intelligence</div>
  <div class="pills">
    <span class="pill"><span class="live"></span><b>Snapshot</b> Jan – Sep 2026</span>
    <span class="pill"><b>ListenBrainz</b> + <b>MusicBrainz</b></span>
    <span class="pill">APAN 5400 · Group 5</span>
  </div>
</div>""")

hero_words = "".join(f'<span class="w" style="animation-delay:{i * 0.07:.2f}s">{w}&nbsp;</span>'
                     for i, w in enumerate("Find the artists".split()))
rotating = "".join(f"<span>{p}</span>" for p in ["rising right now.", "gaining listeners.", "worth a closer look.", "rising right now."])
bars = "".join(
    f'<i style="--h:{35 + 60 * abs(((i * 37) % 23) / 23 - 0.35):.0f};--d:{0.7 + ((i * 13) % 9) / 10:.2f}s;--l:{-((i * 7) % 11) / 10:.2f}s"></i>'
    for i in range(22))
html(f"""
<div class="hero"><div class="hero-grid">
  <div class="hero-left">
    <div class="eyebrow rise">Artist discovery for A&amp;R · by region, genre and growth</div>
    <div class="headline">{hero_words}<br><span class="rotator"><span class="rot-track">{rotating}</span></span></div>
    <div class="sub">Search {META['artists']:,} artists, see who is gaining listeners and why they rank where they do,
    then explore by region and genre or compare artists side by side.</div>
  </div>
  <div class="viz" aria-hidden="true">{bars}</div>
</div></div>""")

stack = ["LISTENBRAINZ", "MUSICBRAINZ", "PYSPARK ETL", "POSTGRESQL", "MONGODB", "FASTAPI", "STREAMLIT",
         "15.89M LISTENING EVENTS", "5% USER SAMPLE", "JAN – SEP 2026"]
items = "".join(f'<span class="{"hl" if i < 7 else ""}">{s}</span><span><i>✦</i></span>' for i, s in enumerate(stack))
html(f'<div class="marquee"><div class="track">{items}{items}</div></div>')

k1, k2, k3, k4 = st.columns(4)
k1.markdown(kpi("Artists in catalog", countup(META["artists"]), "MusicBrainz profiles", 0.1), unsafe_allow_html=True)
k2.markdown(kpi("Shortlisted &amp; scored", countup(META["shortlisted"]), "Passed the growth rules, Jun → Sep", 0.18), unsafe_allow_html=True)
k3.markdown(kpi("Countries represented", countup(SHORT["country"].nunique()), "Among shortlisted artists", 0.26), unsafe_allow_html=True)
k4.markdown(kpi("Listening events", countup(META["listening_events"]), "5% ListenBrainz user sample", 0.34), unsafe_allow_html=True)
st.write("")
st.write("")

tabs = st.tabs(["Artist Search", "Ranking", "Map", "Genres", "Compare", "How It Works"])


# ---------- Tab: artist search ----------

with tabs[0]:
    s1, s2, s3 = st.columns([2, 1, 3])
    keyword = s1.text_input("Search an artist", value="Steve Lacy", max_chars=100,
                            placeholder="Accents optional: adela finds ADÉLA")
    country_options = ["All countries"] + sorted(A["country_name"].dropna().unique())
    country_pick = s2.selectbox("Country", country_options, key="search_country")
    code = None
    if country_pick != "All countries":
        code = A.loc[A["country_name"] == country_pick, "country"].iloc[0]
    results = da.search(keyword, code) if keyword.strip() else A.iloc[0:0]

    if not keyword.strip():
        st.info("Type an artist name to start.")
    elif results.empty:
        st.info(f"No artists match “{keyword}”{' in ' + country_pick if code else ''}. Try another name.")
    else:
        labels = {da.label(r): int(r["aid"]) for _, r in results.iterrows()}
        choice = s3.selectbox(f"{len(results)} match(es)", list(labels))
        artist = A.loc[labels[choice]]
        growth = da.growth(int(artist["aid"]))
        ranked = pd.notna(artist["priority_rank"])

        meta_line = " · ".join(escape(str(x)) for x in [artist["artist_type"], artist["area_name"] or artist["country_name"],
                                                          artist["disambiguation"]] if x and pd.notna(x))
        if ranked:
            score = float(artist["marketing_priority_score"])
            score_html = (f'<div class="ringwrap"><div class="ring" style="--score:{score:.2f}"></div>'
                          f'<div class="ringtxt"><div class="num">{score:.1f}</div><div class="of">PRIORITY SCORE</div></div></div>'
                          f'<div style="text-align:right;margin-top:16px"><span class="rank">RANK #{int(artist["priority_rank"])} OF {META["shortlisted"]}</span></div>')
        else:
            score_html = ('<div style="text-align:right"><span class="rank off">NOT SHORTLISTED</span>'
                          '<div class="ksub" style="margin-top:12px">No priority score. See the rule check below.</div></div>')
        html(f"""
<div class="spin"><div class="glass artist">
  <div style="display:flex; justify-content:space-between; gap:32px; flex-wrap:wrap; align-items:center;">
    <div style="flex: 2 1 420px; min-width:0;">
      <div class="label">Artist profile</div>
      <div class="aname" style="margin-top:12px">{escape(artist['artist_name'])}</div>
      <div class="ameta">{meta_line or '&nbsp;'}</div>
      <div class="label" style="margin-bottom:10px">Genres</div>{chips(artist['genre_list'])}
      <div class="label" style="margin:10px 0 10px 0">Tags</div>{chips(artist['tag_list'], 'tag')}
    </div>
    <div style="flex: 0 1 230px;">{score_html}</div>
  </div>
</div></div>""")
        st.write("")

        u = growth["unique_listeners"]
        m1, m2, m3, m4 = st.columns(4)
        m1.markdown(kpi("Avg monthly listeners", num(u.mean()), "Unique listeners per month", 0.05), unsafe_allow_html=True)
        m2.markdown(kpi("Peak month", num(u.max()), "Most listeners in one month", 0.1), unsafe_allow_html=True)
        m3.markdown(kpi("Months active", f"{int((growth['adjusted_listens'] > 0).sum())}<span style='color:var(--mute);font-size:20px'> / 9</span>",
                        "Months with any listens", 0.15), unsafe_allow_html=True)
        m4.markdown(kpi("Growth months", f"{int((growth['listener_growth_pct'] > 0).sum())}<span style='color:var(--mute);font-size:20px'> / 8</span>",
                        "Listeners up vs. prior month", 0.2), unsafe_allow_html=True)

        section("01", "Audience over time", "Unique listeners per month in the 5% sample")
        c1, c2 = st.columns([3, 2])
        with c1:
            base = alt.Chart(growth).encode(
                x=alt.X("month_label:O", sort=da.MONTH_LABELS, title=None, axis=alt.Axis(labelAngle=0)),
                y=alt.Y("unique_listeners:Q", title=None),
                tooltip=[alt.Tooltip("month_label:O", title="Month"), alt.Tooltip("unique_listeners:Q", title="Unique listeners", format=",")])
            area = base.mark_area(line={"color": ACCENT, "strokeWidth": 2.5}, interpolate="monotone",
                                  color=alt.Gradient(gradient="linear", x1=1, x2=1, y1=1, y2=0,
                                                     stops=[alt.GradientStop(color="rgba(94,234,212,0)", offset=0),
                                                            alt.GradientStop(color="rgba(94,234,212,0.32)", offset=1)]))
            st.altair_chart(style(area + base.mark_circle(size=60, color=ACCENT, stroke="#06080B", strokeWidth=2), 280),
                            width="stretch", theme=None)
        with c2:
            g2 = growth.dropna(subset=["listener_growth_pct"])
            bars_c = alt.Chart(g2).mark_bar(cornerRadius=5, size=18).encode(
                x=alt.X("month_label:O", sort=da.MONTH_LABELS, title=None, axis=alt.Axis(labelAngle=0)),
                y=alt.Y("listener_growth_pct:Q", title="Growth vs. prior month (%)"),
                color=alt.condition("datum.listener_growth_pct >= 0", alt.value(ACCENT), alt.value(NEGATIVE)),
                tooltip=[alt.Tooltip("month_label:O", title="Month"), alt.Tooltip("listener_growth_pct:Q", title="Growth %", format=".1f")])
            st.altair_chart(style(bars_c, 280), width="stretch", theme=None)

        if ranked:
            section("02", "What drives the score", "Percentile among shortlisted artists · weight in brackets")
            comp = pd.DataFrame({"Component": list(da.COMPONENTS.values()),
                                 "Score": [float(artist[c]) for c in da.COMPONENTS]})
            enc_y = alt.Y("Component:N", sort=None, title=None,
                          axis=alt.Axis(labelLimit=260, labelFont=SANS, labelFontSize=12, labelColor="#A3AFBD"))
            track = alt.Chart(comp).mark_bar(size=10, cornerRadius=5, color="rgba(255,255,255,0.06)").encode(
                x=alt.X("full:Q", scale=alt.Scale(domain=[0, 100]), title=None, axis=alt.Axis(grid=False, labels=False, ticks=False)),
                y=enc_y).transform_calculate(full="100")
            fill = alt.Chart(comp).mark_bar(size=10, cornerRadius=5).encode(
                x=alt.X("Score:Q", scale=alt.Scale(domain=[0, 100])), y=enc_y,
                color=alt.Color("Score:Q", scale=alt.Scale(domain=[0, 100], range=["#1E6F68", ACCENT]), legend=None),
                tooltip=["Component", alt.Tooltip("Score:Q", format=".1f")])
            text = alt.Chart(comp).mark_text(align="left", dx=8, color="#EEF2F6", font=MONO, fontSize=11).encode(
                x="Score:Q", y=enc_y, text=alt.Text("Score:Q", format=".0f"))
            st.altair_chart(style(track + fill + text, 220), width="stretch", theme=None)
        else:
            section("02", "Why is this artist not shortlisted?", "The shortlist targets rising artists: all six rules must pass")
            rows = "".join(
                f'<div class="rule" style="animation-delay:{0.06 * n:.2f}s"><span><span class="{"ok" if ok else "no bad"}">{"✓" if ok else "✕"}</span>'
                f'{escape(rule)}</span><span class="v">{escape(value)}</span></div>'
                for n, (rule, ok, value) in enumerate(da.shortlist_rules(growth)))
            html(f'<div class="glass" style="padding:10px 26px">{rows}</div>')


# ---------- Tab: ranking ----------

with tabs[1]:
    f1, f2, f3, f4 = st.columns([2, 2, 2, 1])
    conts = f1.multiselect("Continent", CONTINENTS, placeholder="All continents")
    pool = SHORT if not conts else SHORT[SHORT["continent"].isin(conts)]
    country_counts = pool["country_name"].value_counts()
    ctrs = f2.multiselect("Country", list(country_counts.index), placeholder="All countries",
                          format_func=lambda c: f"{c} ({country_counts[c]})")
    genre_counts = da.genre_stats(min_artists=1).set_index("genre")["artists"]
    genre = f3.selectbox("Genre", ["All genres"] + list(genre_counts.index),
                         format_func=lambda g: g if g == "All genres" else f"{g} ({genre_counts[g]})")
    top_n = f4.selectbox("Show", [25, 50, 100, 614], index=0)
    ranking = da.rankings(conts, ctrs, None if genre == "All genres" else genre)

    if ranking.empty:
        st.info("No shortlisted artists match these filters.")
    else:
        section("01", "Top of the list", f"{len(ranking)} artists match · overall rank among {META['shortlisted']}")
        podium = st.columns(3)
        for i, (col, (_, row)) in enumerate(zip(podium, ranking.head(3).iterrows())):
            col.markdown(f"""
<div class="glass pod" style="animation-delay:{i * 0.08:.2f}s">
  <div class="big">{int(row['priority_rank']):02d}</div>
  <div class="nm">{escape(row['artist_name'])}</div>
  <div class="mt">{escape(str(row['country_name'] or '—'))} · {escape(', '.join(row['genre_list'][:2]) or 'no genre')}</div>
  <div class="sc">{row['marketing_priority_score']:.2f}<small> / 100</small></div>
</div>""", unsafe_allow_html=True)
        section("02", "Full ranking", f"Top {min(top_n, len(ranking))}")
        ranking_table(ranking.head(top_n))


# ---------- Tab: map ----------

with tabs[2]:
    m1, m2 = st.columns([1, 1])
    region = m1.selectbox("Region", ["World"] + CONTINENTS)
    metric = m2.radio("Color countries by", ["Number of rising artists", "Average priority score"], horizontal=True)
    cs = da.country_stats(None if region == "World" else region)

    if cs.empty:
        st.info("No shortlisted artists in this region.")
    else:
        color_col = "artists" if metric.startswith("Number") else "avg_score"
        fig = px.choropleth(
            cs, locations="iso3", color=color_col, hover_name="country_name",
            hover_data={"iso3": False, "artists": True, "avg_score": ":.1f", "top_artist": True},
            labels={"artists": "Rising artists", "avg_score": "Avg score", "top_artist": "Top artist"},
            color_continuous_scale=[[0, "#123B37"], [0.5, "#2DD4BF"], [1, "#CCFBF1"]],
            # Cap the count scale so the US (350 artists) does not wash out every other country
            range_color=(1, 40) if color_col == "artists" else None)
        fig.update_geos(bgcolor="rgba(0,0,0,0)", showframe=False, showcoastlines=False, showcountries=True,
                        countrycolor="rgba(255,255,255,0.10)", showland=True, landcolor="#141B23",
                        showocean=False, showlakes=False, projection_type="natural earth",
                        fitbounds="locations" if region != "World" else False)
        fig.update_layout(height=470, margin=dict(l=0, r=0, t=10, b=0), paper_bgcolor="rgba(0,0,0,0)",
                          font=dict(family="Inter, sans-serif", color="#A3AFBD"),
                          coloraxis_colorbar=dict(title=None, thickness=10, len=0.6, outlinewidth=0, tickfont=dict(color="#7C8A9C")),
                          hoverlabel=dict(bgcolor="#111821", bordercolor="#5EEAD4", font=dict(color="#EEF2F6")))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        section("01", "Countries", f"{len(cs)} countries with rising artists in {region.lower() if region != 'World' else 'the sample'}")
        c1, c2 = st.columns([2, 3])
        with c1:
            st.dataframe(cs[["country_name", "artists", "avg_score", "top_artist"]], hide_index=True, width="stretch", height=380,
                         column_config={"country_name": "Country", "artists": st.column_config.NumberColumn("Rising artists"),
                                        "avg_score": st.column_config.NumberColumn("Avg score", format="%.1f"),
                                        "top_artist": "Top artist"})
        with c2:
            pick = st.selectbox("See the artists in one country", list(cs["country_name"]))
            ranking_table(da.rankings(countries=[pick]), height=338)


# ---------- Tab: genres ----------

with tabs[3]:
    gs = da.genre_stats(min_artists=3)
    section("01", "Genre trends", "Most common genres among the 614 rising artists (genres with 3+ artists)")
    t1, t2 = st.columns([3, 2])
    with t1:
        top = gs.head(15)
        y = alt.Y("genre:N", sort=alt.EncodingSortField("artists", order="descending"), title=None,
                  axis=alt.Axis(labelLimit=180, labelFont=SANS, labelFontSize=12, labelColor="#A3AFBD"))
        gbar = alt.Chart(top).mark_bar(size=13, cornerRadius=6).encode(
            x=alt.X("artists:Q", title="Rising artists"), y=y,
            color=alt.Color("avg_score:Q", scale=alt.Scale(range=["#1E6F68", ACCENT]), title="Avg score"),
            tooltip=[alt.Tooltip("genre:N", title="Genre"), alt.Tooltip("artists:Q", title="Artists"),
                     alt.Tooltip("avg_score:Q", title="Avg score", format=".1f"),
                     alt.Tooltip("median_growth:Q", title="Median growth Jun→Sep %", format=".0f")])
        gtext = alt.Chart(top).mark_text(align="left", dx=6, color="#EEF2F6", font=MONO, fontSize=10.5).encode(
            x="artists:Q", y=y, text="artists:Q")
        st.altair_chart(style(gbar + gtext, 430), width="stretch", theme=None)
    with t2:
        st.caption("Fastest-growing genres (median listener growth, June → September)")
        fast = gs.sort_values("median_growth", ascending=False).head(10)
        st.dataframe(fast[["genre", "artists", "median_growth", "avg_score"]], hide_index=True, width="stretch", height=398,
                     column_config={"genre": "Genre", "artists": st.column_config.NumberColumn("Artists"),
                                    "median_growth": st.column_config.NumberColumn("Median growth %", format="%.0f"),
                                    "avg_score": st.column_config.NumberColumn("Avg score", format="%.1f")})

    section("02", "Genre explorer", "Pick a genre to see its rising artists")
    all_genres = da.genre_stats(min_artists=1)
    gpick = st.selectbox("Genre", list(all_genres["genre"]),
                         format_func=lambda g: f"{g} ({int(all_genres.set_index('genre').loc[g, 'artists'])} rising)")
    st.caption(f"{da.catalog_genre_count(gpick):,} artists in the whole catalog are tagged “{gpick}”; "
               f"these are the ones on the shortlist.")
    ranking_table(da.rankings(genre=gpick))


# ---------- Tab: compare ----------

with tabs[4]:
    section("01", "Compare artists", "Pick up to four artists · shortlisted artists first, or add anyone from the catalog")
    short_labels = {da.label(r): int(r["aid"]) for _, r in SHORT.iterrows()}
    if "extra" not in st.session_state:
        st.session_state.extra = {}
    options = {**short_labels, **st.session_state.extra}
    default = [l for l in options if l.startswith(("ADÉLA  ·", "Steve Lacy  ·", "Bonobo  ·  GB"))]
    c1, c2 = st.columns([3, 2])
    picked = c1.multiselect("Artists", list(options), default=default[:3], max_selections=4)
    with c2:
        add_kw = st.text_input("Add any artist", placeholder="e.g. Ed Sheeran, Linkin Park")
        if add_kw.strip():
            found = da.search(add_kw)
            if found.empty:
                st.caption("No match.")
            else:
                found_labels = {da.label(r): int(r["aid"]) for _, r in found.iterrows()}
                add_pick = st.selectbox("Matches", list(found_labels), key="add_pick")
                if st.button("Add to comparison"):
                    st.session_state.extra[add_pick] = found_labels[add_pick]
                    st.rerun()

    if not picked:
        st.info("Choose at least one artist.")
    else:
        index_view = st.toggle("Show as growth index (January = 100)", value=False,
                               help="Puts small and large artists on the same scale")
        frames = []
        for lab in picked:
            g = da.growth(options[lab]).assign(artist=lab.split("  ·  ")[0] + (" (" + lab.split("  ·  ")[1] + ")"))
            base_v = g["unique_listeners"].iloc[0] if len(g) else 0
            g["value"] = g["unique_listeners"] / base_v * 100 if index_view and base_v else g["unique_listeners"]
            frames.append(g)
        comp = pd.concat(frames)
        line = alt.Chart(comp).mark_line(strokeWidth=2.5, interpolate="monotone", point=alt.OverlayMarkDef(size=50, filled=True)).encode(
            x=alt.X("month_label:O", sort=da.MONTH_LABELS, title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("value:Q", title="Index (Jan = 100)" if index_view else "Unique listeners"),
            color=alt.Color("artist:N", scale=alt.Scale(range=SERIES), title=None),
            tooltip=[alt.Tooltip("artist:N", title="Artist"), alt.Tooltip("month_label:O", title="Month"),
                     alt.Tooltip("unique_listeners:Q", title="Unique listeners", format=",")])
        st.altair_chart(style(line, 340), width="stretch", theme=None)

        rows = []
        for lab in picked:
            r = A.loc[options[lab]]
            g = da.growth(int(r["aid"])).set_index("month")["unique_listeners"]
            rows.append({"Artist": r["artist_name"], "Country": r["country_name"],
                         "Rank": None if pd.isna(r["priority_rank"]) else int(r["priority_rank"]),
                         "Score": r["marketing_priority_score"], "Jun listeners": g.get(6), "Sep listeners": g.get(9),
                         "Top genres": ", ".join(r["genre_list"][:3])})
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch",
                     column_config={"Rank": st.column_config.NumberColumn(format="%d"),
                                    "Score": st.column_config.NumberColumn(format="%.2f")})


# ---------- Tab: how it works ----------

with tabs[5]:
    section("01", "Data flow", "From raw listening events to this page")
    html("""
<div class="flow">
  <div class="glass step rise"><div class="k">01 · SOURCE</div><div class="h">ListenBrainz + MusicBrainz</div><div class="p">Open listening events and artist metadata, linked by artist ID</div></div>
  <div class="glass step core rise" style="animation-delay:.06s"><div class="k">02 · ETL</div><div class="h">PySpark</div><div class="p">5% user sample, cleaning, artist matching, monthly metrics, scoring</div></div>
  <div class="glass step core rise" style="animation-delay:.12s"><div class="k">03 · STORE</div><div class="h">PostgreSQL + MongoDB</div><div class="p">Structured metrics and flexible genre/tag metadata</div></div>
  <div class="glass step rise" style="animation-delay:.18s"><div class="k">04 · SERVE</div><div class="h">FastAPI</div><div class="p">REST endpoints used by the course version of this app</div></div>
  <div class="glass step rise" style="animation-delay:.24s"><div class="k">05 · PUBLISH</div><div class="h">This website</div><div class="p">Public version reads a Parquet snapshot of both databases</div></div>
</div>""")

    section("02", "How the shortlist and score work", "Design choices from the pipeline")
    w1, w2 = st.columns(2)
    w1.markdown("""
<div class="glass why"><div class="label">Six shortlist rules</div><div class="h">Find artists who are rising now</div>
<div class="p">June listeners ≥ 10 and September listeners ≥ 30 avoid tiny bases (1 → 10 listeners is +900%, but only 9 people).
Artists must be active in 4+ months, and both listeners and listener share must grow from June to September,
the most recent quarter. These are heuristic thresholds, not statistically optimized values.</div></div>""", unsafe_allow_html=True)
    w2.markdown("""
<div class="glass why"><div class="label">Marketing Priority Score</div><div class="h">75% growth, 25% stability and size</div>
<div class="p">Listener growth 30%, listener-share growth 25%, adjusted listening growth 20%, growth consistency 15%,
September audience 10%. Each metric is a percentile among shortlisted artists. Listens above 500 per user per day are
down-weighted. The score prioritizes research; it does not predict commercial success.</div></div>""", unsafe_allow_html=True)

    section("03", "Limitations", "")
    html("""<div class="glass why"><div class="p">
• A 5% ListenBrainz user sample (3,503 users) skews toward the US and UK and is not the whole streaming market.<br>
• Artists who first appear after July cannot be shortlisted, because the score needs a June baseline.<br>
• Score weights were set from business logic and have not been back-tested against later months.
</div></div>""")


# ---------- Footer ----------

html("""
<div class="foot">
  <div><div class="label">Data</div><p>Listening data: ListenBrainz (CC0), deterministic 5% user sample, January–September 2026.
  Artist data: MusicBrainz (core data CC0; genres and tags CC BY-NC-SA 3.0). Non-commercial student project.</p></div>
  <div><div class="label">Built by</div><p>APAN 5400 Fundamentals of Data Engineering, Columbia University · Group 5:
  Angela Chao, Jonathan Shih, Shayla Peng, Yuling Chen, Leo Chen.</p></div>
</div>""")
