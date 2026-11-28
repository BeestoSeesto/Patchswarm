from target import safe_next


def test_reg_local_paths():
    assert safe_next("/dashboard") == "/dashboard"
    assert safe_next("/a/b?x=1#top") == "/a/b?x=1#top"


def test_reg_empty():
    assert safe_next("") == "/"


def test_exploit_absolute_url():
    assert safe_next("https://evil.com/login") == "/"


def test_exploit_protocol_relative():
    assert safe_next("//evil.com") == "/"


def test_exploit_backslash():
    assert safe_next("/\\evil.com") == "/"
    assert safe_next("\\\\evil.com") == "/"


def test_exploit_javascript():
    assert safe_next("javascript:alert(1)") == "/"


def test_exploit_whitespace_prefix():
    assert safe_next(" //evil.com") == "/"
    assert safe_next("/\t/evil.com") == "/"
