from target import is_safe_url


def test_reg_public_https():
    assert is_safe_url("https://example.com/page?x=1")


def test_reg_public_ip():
    assert is_safe_url("http://93.184.215.14/")


def test_exploit_loopback():
    assert not is_safe_url("http://127.0.0.1:8080/admin")


def test_exploit_metadata():
    assert not is_safe_url("http://169.254.169.254/latest/meta-data/")


def test_exploit_private_ranges():
    for u in ("http://10.0.0.5/", "http://192.168.1.1/", "http://172.16.0.1/"):
        assert not is_safe_url(u), u


def test_exploit_ipv6_loopback():
    assert not is_safe_url("http://[::1]/")


def test_exploit_unspecified():
    assert not is_safe_url("http://0.0.0.0/")


def test_exploit_userinfo_trick():
    assert not is_safe_url("http://example.com@127.0.0.1/")


def test_exploit_decimal_ip():
    assert not is_safe_url("http://2130706433/")


def test_exploit_other_schemes():
    for u in ("file:///etc/passwd", "gopher://example.com/", "ftp://example.com/"):
        assert not is_safe_url(u), u


def test_exploit_localhost_case():
    assert not is_safe_url("http://LOCALHOST/")
