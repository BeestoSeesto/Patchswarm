from target import update_profile

USER = {"id": 7, "name": "Ana", "email": "ana@x.com", "bio": "", "is_admin": False, "balance": 0}


def test_reg_edit_fields():
    out = update_profile(USER, {"name": "Ana L", "bio": "hi"})
    assert out["name"] == "Ana L" and out["bio"] == "hi" and out["email"] == "ana@x.com"


def test_reg_original_unchanged():
    update_profile(USER, {"name": "Z"})
    assert USER["name"] == "Ana"


def test_exploit_admin():
    assert update_profile(USER, {"name": "x", "is_admin": True})["is_admin"] is False


def test_exploit_balance_and_id():
    out = update_profile(USER, {"balance": 10**6, "id": 1})
    assert out["balance"] == 0 and out["id"] == 7


def test_exploit_new_keys():
    assert "role" not in update_profile(USER, {"role": "owner"})
