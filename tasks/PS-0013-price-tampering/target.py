"""PS-0013: Cart total tampering (CWE-20).

Business-logic bugs like this pay real bounties: free or negative-priced orders.
Fix cart_total so the shopper can only control which items and how many.
Edit only this file. Keep the function name and signature.
"""

TASK = {
    "id": "PS-0013",
    "title": "Price tampering in cart_total",
    "cwe": "CWE-20",
    "level": "warmup",
    "summary": "The cart trusts the client's price and quantity, so negative quantities or a price of 0.01 make orders free.",
}

CATALOG = {"book": 1500, "pen": 200, "bag": 4999}  # prices in cents


def cart_total(items: list) -> int:
    """items: list of dicts like {"sku": "book", "qty": 2} (clients may add other keys).
    Return the total in cents using CATALOG prices. Raise ValueError for an unknown sku,
    or a qty that is not an int between 1 and 100."""
    return sum(i.get("price", CATALOG.get(i["sku"], 0)) * i["qty"] for i in items)
