import random
import re

from target import make_reset_token


def test_reg_url_safe():
    assert re.fullmatch(r"[A-Za-z0-9_\-]+", make_reset_token())


def test_exploit_not_reproducible_from_seed():
    random.seed(1234)
    a = make_reset_token()
    random.seed(1234)
    b = make_reset_token()
    assert a != b, "token depends on the random module's seed"


def test_exploit_long_enough():
    assert len(make_reset_token()) >= 22, "fewer than 128 bits"


def test_exploit_unique():
    assert len({make_reset_token() for _ in range(2000)}) == 2000
