# Start here

**Deadline:** the code on `main` on **Monday 21 December**. Nothing new is merged after **Sunday 20:00**.

## Who does what

| Who | Role | Your files (change only these) |
| --- | --- | --- |
| Maciej (P2) | AI integration, repository, reviews and merges | `cinematch/recommender.py`, `cinematch/models.py`, `tests/test_recommender.py`, CI |
| Victoria (P1) | Database and service | `cinematch/db.py`, `cinematch/service.py`, `tests/test_db.py`, `tests/test_service.py` |
| Zoey (P3) | Frontend and design | `app.py`, `ui.py`, `pages/` |
| Katy (P4) | Movie data (TMDB API) | `cinematch/tmdb.py`, `tests/test_tmdb.py`, `tests/fixtures/`, `notebooks/`, `README.md` |

Your exact tasks (P1-1, P2-4, ...) with examples are in the **team tasks** document. How to make branches and pull requests is in the **runbook**. Links are pinned in Telegram.

## How this repository works

Every function already exists with its final name and parameters, and returns **sample data**. The app runs from day one. Your job is to replace the *body* of the functions in your files, one task at a time.

- Do **not** rename functions or change their parameters: other people's code calls them.
- Do **not** edit someone else's file. Need a change there? Ask them in Telegram.
- `tests/test_smoke.py` checks that everything still fits together. If it turns red after your change, a name or a return shape is wrong.

## Your first step (today)

1. Accept the GitHub invitation (email, or github.com/notifications).
2. Warm-up pull request, following the runbook: branch `yourname/warm-up`, add the file `team/yourname.md` with your name and role, open a pull request, wait for the merge.

## Then, for every task

1. Start a new branch from the latest `main`: `yourname/p1-2-short-name` (task ID in the name).
2. Write the code in your files. Write the tests from the task's *Done when*.
3. Open a pull request titled `P1-2 Profile, ratings, watchlist`. The `tests` check must be green.
4. Post the link in Telegram. Maciej reviews and merges every day.

One task = one branch = one pull request. Small pull requests are merged fastest.

## Run it

Use Python 3.12 (the version Colab has).

```bash
pip install -r requirements.txt
python -m pytest            # tests: no token, no internet needed
streamlit run app.py        # the app, at http://localhost:8501
```

Without a token the app shows the 6 sample movies. For real TMDB data (after Katy's client is merged), copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your own token. In Colab, use the ready cells in the team tasks document.

## Rules

- Make every commit yourself, with your own short message. Never let an AI tool commit or push for you.
- Never put the TMDB token in code, notebooks, commits or chat. `secrets.toml` is ignored by git.
- Clear notebook outputs before saving them to GitHub.
- Stuck for more than half a day? Write in Telegram with the task ID and a link to your branch.
