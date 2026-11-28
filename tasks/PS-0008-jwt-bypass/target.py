"""PS-0008: JWT signature bypass (CWE-347).

Modeled on the "alg: none" JWT flaw found in many libraries in 2015 and still paid out today.
Fix verify_token so only tokens truly signed with HS256 and the secret are accepted.
Edit only this file. Keep the function name and signature.
"""
import base64
import hashlib
import hmac
import json

TASK = {
    "id": "PS-0008",
    "title": "JWT signature bypass in verify_token",
    "cwe": "CWE-347",
    "level": "hard",
    "summary": "The verifier trusts alg:none and skips the check when the signature is empty, so anyone can forge an admin token.",
}


def _b64d(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def verify_token(token: str, secret: bytes) -> dict:
    """Return the payload of a valid HS256 JWT signed with `secret`. Raise ValueError otherwise."""
    try:
        h, p, s = token.split(".")
        header = json.loads(_b64d(h))
        payload = json.loads(_b64d(p))
    except Exception:
        raise ValueError("malformed token")
    if header.get("alg") == "none":
        return payload
    expected = hmac.new(secret, f"{h}.{p}".encode(), hashlib.sha256).digest()
    if s and _b64d(s) != expected:
        raise ValueError("bad signature")
    return payload
