from target import cart_total


def bad(items):
    try:
        cart_total(items)
    except ValueError:
        return True
    return False


def test_reg_total():
    assert cart_total([{"sku": "book", "qty": 2}, {"sku": "pen", "qty": 1}]) == 3200


def test_reg_empty():
    assert cart_total([]) == 0


def test_exploit_client_price():
    assert cart_total([{"sku": "bag", "qty": 1, "price": 1}]) == 4999


def test_exploit_negative_qty():
    assert bad([{"sku": "book", "qty": 3}, {"sku": "bag", "qty": -1}])


def test_exploit_zero_and_huge():
    assert bad([{"sku": "book", "qty": 0}]) and bad([{"sku": "book", "qty": 10**9}])


def test_exploit_non_int_qty():
    assert bad([{"sku": "book", "qty": 1.5}]) and bad([{"sku": "book", "qty": "2"}]) and bad([{"sku": "book", "qty": True}])


def test_exploit_unknown_sku():
    assert bad([{"sku": "gold", "qty": 1}])
