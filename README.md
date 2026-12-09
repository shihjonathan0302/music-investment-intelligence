# Music Investment Intelligence

**Find the artists worth a closer look.** A web app that helps record-label A&R teams spot artists whose audience is growing, explore them by region and genre, and see exactly why each one ranks where it does.

Built for APAN 5400 *Fundamentals of Data Engineering* at Columbia University (Group 5), on 15.9 million real listening events from ListenBrainz and artist metadata from MusicBrainz.

[![Live demo](https://img.shields.io/badge/Live%20demo-music--investment--intelligence.streamlit.app-5EEAD4?style=for-the-badge&logo=streamlit&logoColor=white)](https://music-investment-intelligence.streamlit.app/)

![Home page](docs/screenshots/hero.png)

## Features

### Artist search
Search 205,822 artists (accents optional: `adela` finds ADÉLA) and filter by country. Each profile shows genres and tags, monthly audience, month-over-month growth, and a breakdown of the Marketing Priority Score.

![Artist profile: Steve Lacy](docs/screenshots/artist.png)

### Why an artist is *not* shortlisted
Famous isn't the same as rising. For artists outside the shortlist, the app re-checks all six rules against their real numbers and shows which ones fail.

![Rule check for Ed Sheeran](docs/screenshots/not_shortlisted.png)

### Ranking with region and genre filters
The 614 shortlisted artists, filterable by continent, country and genre.

![Ranking](docs/screenshots/ranking.png)

### Map, genres and comparison
- **Map**: where rising artists come from, colored by count or average score
- **Genres**: which genres have the most rising artists and which grow fastest, plus a genre explorer
- **Compare**: overlay up to four artists' monthly listeners, raw or as a growth index (January = 100)

![Genre trends](docs/screenshots/genres.png)

![Compare artists](docs/screenshots/compare.png)

## How it works

```
ListenBrainz + MusicBrainz  →  PySpark ETL  →  PostgreSQL + MongoDB  →  FastAPI  →  web app
   (open data dumps)          (clean, match,    (metrics & scores |     (course
                               aggregate,        genres & tags)          version)
                               score)
```

| Step | What happens |
|---|---|
| Ingest | Read only the needed Parquet partitions from a 245 GB ListenBrainz dump with HTTP range requests |
| Sample | Deterministic 5% of users (3,503), January–September 2026, keeping each user's full history |
| Clean | Validate artist IDs, split collaborations across credited artists, down-weight days with over 500 listens per user |
| Store | PostgreSQL for structured metrics and rankings; MongoDB for variable-length genres and tags |
| Score | Six eligibility rules, then a weighted percentile score (below) |

**Shortlist rules** (all must pass): at least 10 listeners in June and 30 in September, active in 4+ of 9 months, more listeners and a higher listener share in September than in June, and listens in June. 614 artists qualify.

**Marketing Priority Score**: listener growth June→September (30%), listener-share growth (25%), adjusted listening growth (20%), growth consistency (15%), September audience size (10%). Each metric is a percentile among shortlisted artists.

> This public version reads a Parquet snapshot of the PostgreSQL and MongoDB tables (`data/`), so it runs without database servers. The course version serves the same data through FastAPI.

## Limitations
- A 5% ListenBrainz user sample skews toward the US and UK and does not represent the whole streaming market.
- Artists who first appear after July cannot be shortlisted, because the score needs a June baseline.
- Thresholds and weights are business-driven heuristics and have not been back-tested against later months.
- The score prioritizes research. It does not predict commercial success or investment returns.

## Tech stack
Python · PySpark · PostgreSQL · MongoDB · FastAPI · Streamlit · pandas · Altair · Plotly

## Try it
Open the live app: **https://music-investment-intelligence.streamlit.app/** (the free tier sleeps when idle, so the first load can take about 30 seconds).

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Data and licensing
- Listening data: [ListenBrainz](https://listenbrainz.org) data dumps (CC0)
- Artist data: [MusicBrainz](https://musicbrainz.org) (core data CC0; genres and tags CC BY-NC-SA 3.0)

Non-commercial student project.

## Team
APAN 5400 Group 5, Columbia University: Angela Chao, Jonathan Shih, Shayla Peng, Yuling Chen, Leo Chen.
