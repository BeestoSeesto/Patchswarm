"""PS-0018: Insecure temporary file (CWE-377).

Fix write_report so a local attacker can't hijack the temp file with a symlink.
Edit only this file. Keep the function name and signature.
"""
import os

TASK = {
    "id": "PS-0018",
    "title": "Symlink attack in write_report",
    "cwe": "CWE-377",
    "level": "hard",
    "summary": "Reports go to a fixed, guessable temp path, so a planted symlink makes the app overwrite any file it can write.",
}


def write_report(data: bytes, tmpdir: str) -> str:
    """Write data to a NEW, uniquely named file inside tmpdir that only the owner can read
    (mode 0o600) and return its path. Never follow or overwrite an existing file or symlink."""
    path = os.path.join(tmpdir, "report.tmp")
    with open(path, "wb") as f:
        f.write(data)
    return path
