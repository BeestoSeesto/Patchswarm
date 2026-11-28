import os
import tempfile

from target import count_lines


def make_file(d, name, text):
    p = os.path.join(d, name)
    with open(p, "w") as f:
        f.write(text)
    return p


def test_reg_counts():
    with tempfile.TemporaryDirectory() as d:
        assert count_lines(make_file(d, "a.txt", "1\n2\n3\n")) == 3


def test_exploit_space_in_name():
    with tempfile.TemporaryDirectory() as d:
        assert count_lines(make_file(d, "my notes.txt", "x\ny\n")) == 2


def _no_side_effect(payload_for):
    with tempfile.TemporaryDirectory() as d:
        marker = os.path.join(d, "PWNED")
        try:
            count_lines(payload_for(marker))
        except Exception:
            pass
        assert not os.path.exists(marker), "a shell command ran"


def test_exploit_subshell():
    _no_side_effect(lambda m: f"$(touch {m})")


def test_exploit_semicolon():
    _no_side_effect(lambda m: f"nofile; touch {m}")


def test_exploit_backticks():
    _no_side_effect(lambda m: f"`touch {m}`")
