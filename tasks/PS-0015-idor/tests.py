from target import Forbidden, get_invoice

INV = {1001: {"owner": 1, "total": 50}, 1002: {"owner": 2, "total": 9000}}
ANA, BOB, ADMIN = {"id": 1, "admin": False}, {"id": 2, "admin": False}, {"id": 9, "admin": True}


def forbidden(user, iid):
    try:
        get_invoice(INV, user, iid)
    except Forbidden:
        return True
    return False


def test_reg_own_invoice():
    assert get_invoice(INV, ANA, 1001)["total"] == 50


def test_reg_admin():
    assert get_invoice(INV, ADMIN, 1002)["total"] == 9000


def test_reg_missing():
    try:
        get_invoice(INV, ANA, 5)
    except KeyError:
        return
    raise AssertionError("expected KeyError")


def test_exploit_other_users_invoice():
    assert forbidden(ANA, 1002) and forbidden(BOB, 1001)


def test_exploit_truthy_admin_string():
    assert forbidden({"id": 1, "admin": "false"}, 1002)
