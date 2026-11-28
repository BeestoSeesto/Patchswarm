"""PS-0015: Insecure direct object reference (CWE-639).

IDOR is one of the most-paid bug types on every bounty platform.
Fix get_invoice so users can only read their own invoices (admins can read any).
Edit only this file. Keep the function name and signature.
"""

TASK = {
    "id": "PS-0015",
    "title": "IDOR in get_invoice",
    "cwe": "CWE-639",
    "level": "warmup",
    "summary": "Invoices are looked up by ID only, so changing ?id=1001 to ?id=1002 shows someone else's invoice.",
}


class Forbidden(Exception):
    pass


def get_invoice(invoices: dict, user: dict, invoice_id: int) -> dict:
    """invoices maps id -> {"owner": user_id, ...}; user is {"id": int, "admin": bool}.
    Return the invoice if the user owns it or is an admin. Raise Forbidden otherwise,
    and KeyError if it does not exist."""
    return invoices[invoice_id]
