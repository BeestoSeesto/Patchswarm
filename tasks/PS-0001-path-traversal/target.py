"""PS-0001: Path traversal in a file-serving helper (CWE-22).

Fix safe_join so a user-supplied path can never resolve outside `base`.
Edit only this file. Keep the function name and signature.
"""
import os

TASK = {
    "id": "PS-0001",
    "title": "Path traversal in safe_join",
    "cwe": "CWE-22",
    "level": "warmup",
    "summary": "A file server joins user paths onto a base folder without checking. '../' escapes the folder.",
}


def safe_join(base: str, user_path: str) -> str:
    """Return the absolute, normalized path of user_path inside base.

    Raise ValueError if the result would be outside base.
    """
    return os.path.join(base, user_path)
