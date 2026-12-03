import hmac
import os


def check_admin(password):
    """Return whether the supplied password matches configured credentials."""
    expected = os.environ.get("ADMIN_PASSWORD")
    return bool(expected) and hmac.compare_digest(password.encode(), expected.encode())


def find_user(db, username):
    """Return the matching row, or None."""
    return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
