# CineMatch

AI-powered movie recommendation web app (course project, team of 4).

- Search movies by title and filter by genre, year and rating (TMDB API)
- Profile with favourite genres, likes, dislikes and a watchlist (SQLite)
- Personal recommendations with a short reason, and "describe what you want" search
  (sentence-transformer embeddings, `all-MiniLM-L6-v2`)

**Team:** see [START_HERE.md](START_HERE.md). Project description and team split: [`docs/`](docs/).

## Run it

Python 3.12:

```bash
pip install -r requirements.txt
python -m pytest
streamlit run app.py
```

For real movie data, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
and paste a TMDB API Read Access Token (free at themoviedb.org, *Settings → API*).

This product uses the TMDB API but is not endorsed or certified by TMDB.
