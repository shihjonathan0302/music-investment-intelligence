# Music Investment Intelligence

Find artists whose audience is growing, explore them by region and genre, and compare them side by side.

**APAN 5400 Fundamentals of Data Engineering · Columbia University · Group 5**

## What it does
- **Artist Search**: profile, genres and tags, monthly audience, and why an artist ranks where it does (accent-insensitive search, optional country filter)
- **Ranking**: the 614 shortlisted artists, filterable by continent, country and genre
- **Map**: where rising artists come from, by count or average score
- **Genres**: genre trends among rising artists, plus a genre explorer
- **Compare**: overlay up to four artists' monthly listeners, raw or as a growth index

## Data
A deterministic 5% sample of ListenBrainz users (15.9M listening events, January–September 2026) joined with MusicBrainz artist metadata. The course project processed it with PySpark and stored it in PostgreSQL (metrics, scores) and MongoDB (genres, tags) behind a FastAPI service. This public version reads a Parquet snapshot of those tables (`data/`), so it runs without database servers.

The Marketing Priority Score is an exploratory ranking for A&R research, not a forecast of commercial success.

Licensing: ListenBrainz listens are CC0. MusicBrainz core data is CC0; genres and tags are CC BY-NC-SA 3.0. Non-commercial student project.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
