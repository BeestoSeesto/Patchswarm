"""PS-0010: Regular-expression denial of service (CWE-1333).

Modeled on ReDoS bugs like the 2019 Cloudflare outage and many npm/PyPI advisories.
Fix is_valid_username so no input can make it run for more than a moment.
Edit only this file. Keep the function name and signature.
"""
import re

TASK = {
    "id": "PS-0010",
    "title": "ReDoS in is_valid_username",
    "cwe": "CWE-1333",
    "level": "hard",
    "summary": "A nested-quantifier regex takes exponential time, so one 30-character username freezes the server.",
}

_PATTERN = re.compile(r"^([a-z0-9]+[._-]?)+$")


def is_valid_username(name: str) -> bool:
    """Valid usernames: 1-64 chars of lowercase letters and digits, optionally separated by single
    '.', '_' or '-' characters (never two in a row, never at the start). A trailing separator is allowed.
    Must return in well under a second for any input."""
    return bool(_PATTERN.match(name))
