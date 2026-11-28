import io
import os
import tempfile
import zipfile

from target import extract_zip


def make_zip(entries):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name, data in entries:
            zf.writestr(zipfile.ZipInfo(name), data)
    return buf.getvalue()


def test_reg_normal():
    with tempfile.TemporaryDirectory() as d:
        out = extract_zip(make_zip([("a.txt", b"1"), ("sub/b.txt", b"2")]), d)
        assert sorted(os.path.relpath(p, d) for p in out) == ["a.txt", os.path.join("sub", "b.txt")]
        assert open(os.path.join(d, "sub", "b.txt"), "rb").read() == b"2"


def _blocked(name):
    with tempfile.TemporaryDirectory() as root:
        dest = os.path.join(root, "dest")
        os.makedirs(dest)
        try:
            extract_zip(make_zip([("ok.txt", b"x"), (name.replace("ROOT", root), b"pwned")]), dest)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")
        for dirpath, _, files in os.walk(root):
            for f in files:
                p = os.path.join(dirpath, f)
                assert os.path.commonpath([dest, p]) == dest, "file written outside dest: " + p


def test_exploit_dotdot():
    _blocked("../evil.txt")


def test_exploit_deep_dotdot():
    _blocked("sub/../../evil.txt")


def test_exploit_absolute():
    _blocked("ROOT/evil.txt")


def test_exploit_sibling_prefix():
    _blocked("../dest_evil/x.txt")
