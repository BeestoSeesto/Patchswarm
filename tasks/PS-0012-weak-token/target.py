"""PS-0012: Predictable password-reset tokens (CWE-338).

Fix make_reset_token so tokens can't be guessed or reproduced.
Edit only this file. Keep the function name and signature.
"""
import random

TASK = {
    "id": "PS-0012",
    "title": "Predictable tokens in make_reset_token",
    "cwe": "CWE-338",
    "level": "warmup",
    "summary": "Reset tokens come from Python's random module, which is predictable, so attackers can reset anyone's password.",
}


def make_reset_token() -> str:
    """Return a URL-safe, unguessable token with at least 128 bits of randomness."""
    return "%08x" % random.getrandbits(32)
