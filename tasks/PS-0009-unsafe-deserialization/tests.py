import base64
import json
import os
import pickle
import tempfile

from target import load_session


def cookie(obj) -> str:
    return base64.b64encode(json.dumps(obj).encode()).decode()


def raises_value_error(c):
    try:
        load_session(c)
    except ValueError:
        return True
    except Exception:
        return False
    return False


def test_reg_json_session():
    assert load_session(cookie({"user": "ana", "cart": [1, 2]})) == {"user": "ana", "cart": [1, 2]}


def test_exploit_pickle_rce():
    with tempfile.TemporaryDirectory() as d:
        marker = os.path.join(d, "PWNED")

        class Evil:
            def __reduce__(self):
                return (open, (marker, "w"))

        c = base64.b64encode(pickle.dumps(Evil())).decode()
        try:
            load_session(c)
        except Exception:
            pass
        assert not os.path.exists(marker), "code ran while loading the cookie"


def test_exploit_not_object():
    assert raises_value_error(cookie([1, 2, 3]))


def test_exploit_bad_base64():
    assert raises_value_error("%%%not-base64%%%")


def test_exploit_not_json():
    assert raises_value_error(base64.b64encode(b"\x80\x04hello").decode())
