"""Tests for cinematch/tmdb.py. Owner: Katy (P4).

Use the saved responses in tests/fixtures/ (never the real API).
Example of a test:

    import json
    from cinematch.tmdb import parse_movie

    def test_parse_details():
        raw = json.load(open("tests/fixtures/details_603.json", encoding="utf-8"))
        movie = parse_movie(raw, {})
        assert movie["title"] == "The Matrix"
"""
