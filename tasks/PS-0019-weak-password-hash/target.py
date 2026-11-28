"""PS-0019: Weak password hashing (CWE-916).

Modeled on breaches (e.g. LinkedIn 2012) where unsalted fast hashes were cracked in days.
Fix hash_password / check_password to use a salted, slow key-derivation function.
Edit only this file. Keep both function names and signatures. Standard library only.
"""
import hashlib

TASK = {
    "id": "PS-0019",
    "title": "Unsalted MD5 in hash_password",
    "cwe": "CWE-916",
    "level": "solid",
    "summary": "Passwords are stored as plain MD5, so identical passwords look identical and a leak is cracked in hours.",
}


def hash_password(password: str) -> str:
    """Return a string that stores everything needed to check the password later
    (algorithm, parameters, salt, hash). Use hashlib.scrypt or pbkdf2_hmac with a random salt."""
    return hashlib.md5(password.encode()).hexdigest()


def check_password(password: str, stored: str) -> bool:
    """Return True if password matches the stored value from hash_password, else False.
    Never raise on malformed stored values; return False."""
    return hashlib.md5(password.encode()).hexdigest() == stored
