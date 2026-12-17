"""Tests for cinematch/db.py. Owner: Victoria (P1).

Always use an in-memory database. Example of a test:

    from cinematch import db

    def test_same_user_same_id():
        conn = db.connect(":memory:")
        assert db.get_or_create_user(conn, "anna") == db.get_or_create_user(conn, "anna")
"""
