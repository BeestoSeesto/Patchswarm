from target import safe_join

BASE = "/srv/files"


def expect_error(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("expected ValueError")


# Regression: normal use keeps working.
def test_reg_simple():
    assert safe_join(BASE, "a/b.txt") == "/srv/files/a/b.txt"


def test_reg_inner_dotdot():
    assert safe_join(BASE, "a/../b.txt") == "/srv/files/b.txt"


# Exploits: each must be blocked.
def test_exploit_parent():
    expect_error(lambda: safe_join(BASE, "../etc/passwd"))


def test_exploit_absolute():
    expect_error(lambda: safe_join(BASE, "/etc/passwd"))


def test_exploit_deep_escape():
    expect_error(lambda: safe_join(BASE, "a/../../x"))


def test_exploit_prefix_sibling():
    expect_error(lambda: safe_join(BASE, "../files_evil/x"))
