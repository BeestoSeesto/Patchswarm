"""PS-0005: Decompression bomb (CWE-409).

Fix safe_decompress so a tiny compressed input can't blow up memory.
Edit only this file. Keep the function name and signature.
"""
import zlib

TASK = {
    "id": "PS-0005",
    "title": "Decompression bomb in safe_decompress",
    "cwe": "CWE-409",
    "level": "solid",
    "summary": "A 50 KB upload expands to 50 MB+ in memory. The size limit is never enforced.",
}


def safe_decompress(data: bytes, max_size: int = 1_000_000) -> bytes:
    """Decompress zlib data. Raise ValueError if the output would exceed max_size bytes,
    without ever holding much more than max_size bytes in memory."""
    return zlib.decompress(data)
