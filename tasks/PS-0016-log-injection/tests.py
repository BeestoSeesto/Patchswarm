from target import log_line


def test_reg_plain():
    assert log_line("LOGIN_FAIL", "ana") == "LOGIN_FAIL user=ana"


def test_exploit_newline_forgery():
    out = log_line("LOGIN_FAIL", "ana\nLOGIN_OK user=admin")
    assert "\n" not in out and "\\n" in out


def test_exploit_carriage_return():
    assert "\r" not in log_line("LOGIN_FAIL", "ana\rLOGIN_OK")


def test_exploit_terminal_escape():
    out = log_line("LOGIN_FAIL", "ana\x1b[2J")
    assert "\x1b" not in out


def test_exploit_unicode_line_separators():
    out = log_line("LOGIN_FAIL", "ana LOGIN_OK\u0085x")
    assert " " not in out and "\u0085" not in out and len(out.splitlines()) == 1
