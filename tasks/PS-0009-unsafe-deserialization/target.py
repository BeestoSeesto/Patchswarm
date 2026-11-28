"""PS-0009: Unsafe deserialization (CWE-502).

Modeled on the deserialization bug class behind many critical remote-code-execution bounties.
Fix load_session so a cookie can never run code on the server.
Edit only this file. Keep the function name and signature.
"""
import base64
import pickle

TASK = {
    "id": "PS-0009",
    "title": "Remote code execution in load_session",
    "cwe": "CWE-502",
    "level": "hard",
    "summary": "A session cookie is unpickled, so a crafted cookie runs any command on the server.",
}


def load_session(cookie: str) -> dict:
    """The cookie is base64 of a JSON object. Return it as a dict.
    Raise ValueError for anything else (bad base64, not JSON, not an object)."""
    return pickle.loads(base64.b64decode(cookie))
