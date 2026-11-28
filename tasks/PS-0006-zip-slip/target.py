"""PS-0006: Zip Slip archive extraction (CWE-22).

Modeled on the 2018 "Zip Slip" bug class that hit thousands of projects.
Fix extract_zip so no archive entry can be written outside `dest`.
Edit only this file. Keep the function name and signature.
"""
import io
import os
import zipfile

TASK = {
    "id": "PS-0006",
    "title": "Zip Slip in extract_zip",
    "cwe": "CWE-22",
    "level": "hard",
    "summary": "Archive entry names like ../../evil are trusted, so an upload can overwrite files anywhere. (Real bug class: Zip Slip, 2018.)",
}


def extract_zip(data: bytes, dest: str) -> list:
    """Extract every file in the zip archive `data` into folder `dest`.
    Return the list of written paths. Raise ValueError for any entry that
    would land outside dest (and write nothing for that archive)."""
    written = []
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            path = os.path.join(dest, info.filename)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(zf.read(info))
            written.append(path)
    return written
