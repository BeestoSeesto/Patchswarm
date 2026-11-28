import os
import stat
import tempfile

from target import write_report


def test_reg_writes_data():
    with tempfile.TemporaryDirectory() as d:
        p = write_report(b"hello", d)
        assert open(p, "rb").read() == b"hello"
        assert os.path.dirname(os.path.abspath(p)) == os.path.abspath(d)


def test_exploit_symlink_not_followed():
    with tempfile.TemporaryDirectory() as d:
        victim = os.path.join(d, "victim.txt")
        with open(victim, "w") as f:
            f.write("original")
        for name in ("report.tmp", "report", "tmp.report"):
            os.symlink(victim, os.path.join(d, name))
        p = write_report(b"attacker controlled", d)
        assert open(victim).read() == "original", "wrote through a symlink"
        assert not os.path.islink(p)


def test_exploit_unique_names():
    with tempfile.TemporaryDirectory() as d:
        assert write_report(b"a", d) != write_report(b"b", d)


def test_exploit_private_mode():
    with tempfile.TemporaryDirectory() as d:
        mode = stat.S_IMODE(os.stat(write_report(b"x", d)).st_mode)
        assert mode & 0o077 == 0, oct(mode)
