"""PS-0002: SQL injection in a user lookup (CWE-89).

Fix find_user so the username can never change the SQL query.
Edit only this file. Keep the function name and signature.
"""
import sqlite3

TASK = {
    "id": "PS-0002",
    "title": "SQL injection in find_user",
    "cwe": "CWE-89",
    "level": "warmup",
    "summary": "The username is pasted straight into the SQL string, so ' OR '1'='1 dumps every user.",
}


def find_user(conn: sqlite3.Connection, username: str) -> list:
    """Return [(id, username)] rows whose username matches exactly."""
    cur = conn.execute(f"SELECT id, username FROM users WHERE username = '{username}'")
    return cur.fetchall()
