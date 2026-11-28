import sqlite3

from target import list_users


def db():
    c = sqlite3.connect(":memory:")
    c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, created INT, password TEXT)")
    c.executemany("INSERT INTO users (username, created, password) VALUES (?,?,?)",
                  [("carol", 3, "pw-c"), ("alice", 1, "pw-a"), ("bob", 2, "pw-b")])
    return c


def bad(**kw):
    try:
        list_users(db(), **kw)
    except ValueError:
        return True
    return False


def test_reg_default():
    assert [u for _, u in list_users(db())] == ["carol", "alice", "bob"]


def test_reg_sorting():
    assert [u for _, u in list_users(db(), "username", "DESC")] == ["carol", "bob", "alice"]
    assert [u for _, u in list_users(db(), "created", "asc")] == ["alice", "bob", "carol"]


def test_exploit_column_injection():
    assert bad(sort_by="(CASE WHEN (SELECT password FROM users WHERE id=1) LIKE 'p%' THEN id ELSE username END)")


def test_exploit_direction_injection():
    assert bad(direction="asc; DROP TABLE users")
    assert bad(direction="asc, (SELECT password FROM users)")


def test_exploit_hidden_column():
    assert bad(sort_by="password")


def test_exploit_numeric_column():
    assert bad(sort_by="1")
