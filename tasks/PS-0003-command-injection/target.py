"""PS-0003: OS command injection in a line counter (CWE-78).

Fix count_lines so a filename can never run a shell command.
Edit only this file. Keep the function name and signature.
"""
import subprocess

TASK = {
    "id": "PS-0003",
    "title": "Command injection in count_lines",
    "cwe": "CWE-78",
    "level": "warmup",
    "summary": "A filename is passed to a shell, so '$(touch PWNED)' runs a command.",
}


def count_lines(filename: str) -> int:
    """Return the number of newline characters in the file."""
    out = subprocess.check_output(f"wc -l < {filename}", shell=True)
    return int(out)
