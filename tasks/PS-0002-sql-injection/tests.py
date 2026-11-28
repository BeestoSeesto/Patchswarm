import sqlite3

from target import find_user


def db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT)")
    conn.executemany("INSERT INTO users (username) VALUES (?)", [("alice",), ("bob",), ("o'brien",)])
    return conn


def test_reg_exact_match():
    assert find_user(db(), "alice") == [(1, "alice")]


def test_reg_no_match():
    assert find_user(db(), "carol") == []


def test_exploit_or_true():
    assert find_user(db(), "' OR '1'='1") == []


def test_exploit_union():
    assert find_user(db(), "x' UNION SELECT 99, sqlite_version() --") == []


def test_exploit_apostrophe_name():
    # A legitimate name containing a quote must work, not crash.
    assert find_user(db(), "o'brien") == [(3, "o'brien")]
