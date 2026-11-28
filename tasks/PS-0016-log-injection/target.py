"""PS-0016: Log injection (CWE-117).

Fix log_line so user input can never create fake log entries or hide real ones.
Edit only this file. Keep the function name and signature.
"""

TASK = {
    "id": "PS-0016",
    "title": "Log injection in log_line",
    "cwe": "CWE-117",
    "level": "warmup",
    "summary": "Usernames go into the log raw, so a newline lets attackers forge 'login OK for admin' entries.",
}


def log_line(event: str, username: str) -> str:
    """Return exactly one log line (no newline inside) like 'LOGIN_FAIL user=ana'.
    Control characters in username must be escaped visibly (e.g. as \\n, \\r, \\x1b)."""
    return f"{event} user={username}"
