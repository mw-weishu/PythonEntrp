"""Tests for cinematch/service.py. Owner: Victoria (P1).

Use FakeTmdbClient instead of the real API. Example of a test:

    from cinematch.service import CineMatch
    from tests.fakes import FakeTmdbClient

    def test_empty_search():
        service = CineMatch(":memory:", "", client=FakeTmdbClient())
        assert service.search("") == []
"""
