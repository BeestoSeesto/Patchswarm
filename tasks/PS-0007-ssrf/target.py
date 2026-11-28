"""PS-0007: Server-side request forgery (CWE-918).

Modeled on the SSRF bug class behind major cloud-metadata breaches (e.g. Capital One, 2019).
Fix is_safe_url so a "fetch this URL for me" feature can't be aimed at internal machines.
Edit only this file. Keep the function name and signature. No DNS or network calls.
"""
from urllib.parse import urlparse

TASK = {
    "id": "PS-0007",
    "title": "SSRF filter bypass in is_safe_url",
    "cwe": "CWE-918",
    "level": "hard",
    "summary": "A URL filter only blocks the word 'localhost', so 127.0.0.1, 169.254.169.254 and tricks like decimal IPs reach internal services.",
}


def is_safe_url(url: str) -> bool:
    """Return True only for http/https URLs whose host is a public name or public IP address.
    Reject loopback, private, link-local, unspecified and other internal addresses in any
    notation, and anything that is not http/https."""
    host = urlparse(url).hostname or ""
    return host != "localhost"
