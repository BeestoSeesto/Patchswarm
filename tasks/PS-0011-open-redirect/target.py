"""PS-0011: Open redirect after login (CWE-601).

Fix safe_next so the ?next= parameter can only send users to a page on this same site.
Edit only this file. Keep the function name and signature.
"""

TASK = {
    "id": "PS-0011",
    "title": "Open redirect in safe_next",
    "cwe": "CWE-601",
    "level": "warmup",
    "summary": "After login the site redirects to ?next= without checking, so phishers send victims to evil.com from a trusted link.",
}


def safe_next(next_url: str) -> str:
    """Return next_url if it is a local path on this site (starts with a single '/'),
    otherwise return '/'."""
    return next_url or "/"
