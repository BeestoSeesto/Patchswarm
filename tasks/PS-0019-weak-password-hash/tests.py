import hashlib
import time

from target import check_password, hash_password


def test_reg_roundtrip():
    h = hash_password("correct horse")
    assert check_password("correct horse", h) and not check_password("wrong", h)


def test_exploit_salted():
    assert hash_password("hunter2") != hash_password("hunter2")


def test_exploit_not_fast_hash():
    h = hash_password("hunter2")
    for algo in ("md5", "sha1", "sha256", "sha512"):
        assert hashlib.new(algo, b"hunter2").hexdigest() not in h, algo


def test_exploit_slow_enough():
    t = time.perf_counter()
    hash_password("x")
    assert time.perf_counter() - t > 0.01, "hashing is too fast to resist cracking"


def test_exploit_malformed_stored():
    for bad in ("", "garbage", "$$$", "5f4dcc3b5aa765d61d8327deb882cf99"):
        assert check_password("password", bad) is False
