"""PS-0004: Stored cross-site scripting in comment rendering (CWE-79).

Fix render_comment so user text is always shown as text, never run as HTML.
Edit only this file. Keep the function name and signature.
"""

TASK = {
    "id": "PS-0004",
    "title": "Cross-site scripting in render_comment",
    "cwe": "CWE-79",
    "level": "warmup",
    "summary": "Comment text goes into HTML unescaped, so <script> tags run in every visitor's browser.",
}


def render_comment(author: str, body: str) -> str:
    """Return the HTML for one comment."""
    return f'<div class="comment" title="{author}"><b>{author}</b><p>{body}</p></div>'
