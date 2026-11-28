"""PS-0017: Spreadsheet formula injection (CWE-1236).

Fix csv_row so exported user data can't run formulas when opened in Excel or Sheets.
Edit only this file. Keep the function name and signature.
"""
import csv
import io

TASK = {
    "id": "PS-0017",
    "title": "Formula injection in csv_row",
    "cwe": "CWE-1236",
    "level": "solid",
    "summary": "A name like =HYPERLINK(...) is exported as-is, so opening the CSV runs attacker formulas.",
}

DANGEROUS = ("=", "+", "-", "@", "\t", "\r")


def csv_row(fields: list) -> str:
    """Return one CSV line (with trailing \\r\\n) for fields. Any cell that starts with a
    DANGEROUS character must be prefixed with a single quote ' so it is shown as text.
    Numbers (int/float) are written as plain numbers, even negative ones."""
    buf = io.StringIO()
    csv.writer(buf).writerow(fields)
    return buf.getvalue()
