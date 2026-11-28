import time

from target import is_valid_username


def test_reg_valid():
    for n in ("ana", "ana.lopez", "a_b-c9", "x1.", "z" * 64):
        assert is_valid_username(n), n


def test_reg_invalid():
    for n in ("", "Ana", "a..b", ".ana", "a b", "z" * 65):
        assert not is_valid_username(n), n


def test_exploit_catastrophic_backtracking():
    evil = "a" * 26 + "!"
    t = time.perf_counter()
    assert not is_valid_username(evil)
    assert time.perf_counter() - t < 0.5, "regex took too long: ReDoS"


def test_exploit_long_input_fast():
    evil = ("a." * 3000) + "!"
    t = time.perf_counter()
    assert not is_valid_username(evil)
    assert time.perf_counter() - t < 0.5
