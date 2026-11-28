"""PS-0020: SQL injection in ORDER BY (CWE-89).

Harder than PS-0002: column names and sort direction can't be passed as ? parameters.
Fix list_users so the sort options can never change the query.
Edit only this file. Keep the function name and signature.
"""
import sqlite3

TASK = {
    "id": "PS-0020",
    "title": "SQL injection in list_users sorting",
    "cwe": "CWE-89",
    "level": "hard",
    "summary": "The sort column and direction are pasted into ORDER BY, where placeholders don't work, so attackers inject SQL.",
}

SORTABLE = ("id", "username", "created")


def list_users(conn: sqlite3.Connection, sort_by: str = "id", direction: str = "asc") -> list:
    """Return [(id, username)] for all users sorted by sort_by (one of SORTABLE) and
    direction ('asc' or 'desc', any case). Raise ValueError for anything else."""
    q = f"SELECT id, username FROM users ORDER BY {sort_by} {direction}"
    return conn.execute(q).fetchall()
