"""Every module imports and every service method returns the right shape.

Owner: Maciej (P2). If this fails after your change, a name or a return
shape no longer matches the contract in cinematch/models.py.
"""

from cinematch import db, models, recommender, tmdb  # noqa: F401
from cinematch.service import CineMatch
from tests.fakes import FakeTmdbClient

MOVIE_KEYS = set(models.Movie.__annotations__)


def make_service() -> CineMatch:
    return CineMatch(":memory:", "", client=FakeTmdbClient())


def test_browsing_returns_movies():
    service = make_service()
    home = service.home()
    assert set(home) == {"trending", "popular"}
    assert home["trending"] and set(home["trending"][0]) == MOVIE_KEYS
    assert isinstance(service.search("matrix"), list)
    assert isinstance(service.browse(genres=["Comedy"]), list)
    assert service.details(603)["id"] == 603
    assert service.genre_names() == sorted(service.genre_names())


def test_user_actions():
    service = make_service()
    user_id = service.login("anna")
    assert isinstance(user_id, int)
    service.rate(user_id, 862, True)
    assert 862 in service.profile(user_id)["liked"]
    on_list = service.toggle_watchlist(user_id, 862)
    assert isinstance(on_list, bool)
    service.set_genres(user_id, ["Comedy"])
    assert set(service.profile_movies(user_id)) == {"liked", "disliked", "watchlist"}


def test_recommendations_have_reasons():
    service = make_service()
    recs = service.recommendations(service.login("anna"), limit=3)
    assert 0 < len(recs) <= 3
    assert set(recs[0]) == {"movie", "score", "reason"}
    assert service.describe("") == []
