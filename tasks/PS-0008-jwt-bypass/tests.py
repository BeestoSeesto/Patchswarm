import base64
import hashlib
import hmac
import json

from target import verify_token

SECRET = b"s3cret-key"


def b64(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def make(header, payload, secret=SECRET, sig=None):
    h, p = b64(json.dumps(header).encode()), b64(json.dumps(payload).encode())
    if sig is None:
        sig = b64(hmac.new(secret, f"{h}.{p}".encode(), hashlib.sha256).digest())
    return f"{h}.{p}.{sig}"


def rejected(tok):
    try:
        verify_token(tok, SECRET)
    except ValueError:
        return True
    return False


def test_reg_valid():
    assert verify_token(make({"alg": "HS256", "typ": "JWT"}, {"user": "ana"}), SECRET) == {"user": "ana"}


def test_reg_garbage():
    assert rejected("not.a.token") and rejected("abc")


def test_exploit_alg_none():
    assert rejected(make({"alg": "none"}, {"user": "admin"}, sig=""))


def test_exploit_alg_none_case():
    assert rejected(make({"alg": "None"}, {"user": "admin"}, sig="")) and rejected(make({"alg": "NONE"}, {"user": "admin"}, sig=""))


def test_exploit_empty_signature():
    assert rejected(make({"alg": "HS256"}, {"user": "admin"}, sig=""))


def test_exploit_wrong_secret():
    assert rejected(make({"alg": "HS256"}, {"user": "admin"}, secret=b"guess"))


def test_exploit_tampered_payload():
    good = make({"alg": "HS256"}, {"user": "ana"})
    h, _, s = good.split(".")
    assert rejected(f"{h}.{b64(json.dumps({'user': 'admin'}).encode())}.{s}")


def test_exploit_other_alg():
    assert rejected(make({"alg": "HS512"}, {"user": "admin"}))
