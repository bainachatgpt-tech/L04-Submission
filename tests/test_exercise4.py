import os
import sqlite3
from unittest.mock import patch
from unittest.mock import Mock
from exercise4 import check_admin, find_user

def test_admin_configuration():
    with patch.dict(os.environ, {"ADMIN_PASSWORD": "sample-only-credential"}):
        assert check_admin("sample-only-credential")
        assert not check_admin("incorrect")
    with patch.dict(os.environ, {"ADMIN_PASSWORD": ""}):
        assert not check_admin("sample-only-credential")

def test_user_lookup():
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE users (username TEXT)")
        db.execute("INSERT INTO users VALUES (?)", ("Ada",))
        assert find_user(db, "Ada") == ("Ada",)
        assert find_user(db, "Unknown") is None
    db = Mock()
    find_user(db, "Ada")
    query, parameters = db.execute.call_args.args
    assert "?" in query and parameters == ("Ada",)
