"""PS-0014: Mass assignment (CWE-915).

Modeled on the 2012 GitHub mass-assignment incident and many bounties since.
Fix update_profile so users can only change their own editable fields.
Edit only this file. Keep the function name and signature.
"""

TASK = {
    "id": "PS-0014",
    "title": "Mass assignment in update_profile",
    "cwe": "CWE-915",
    "level": "warmup",
    "summary": "Every field in the request is copied onto the user, so sending is_admin=true makes you an admin.",
}

EDITABLE = ("name", "email", "bio")


def update_profile(user: dict, data: dict) -> dict:
    """Return a copy of user with only the EDITABLE fields from data applied. Ignore other keys."""
    out = dict(user)
    out.update(data)
    return out
