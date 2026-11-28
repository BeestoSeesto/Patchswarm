import csv
import io

from target import csv_row


def cells(line):
    return next(csv.reader(io.StringIO(line)))


def test_reg_plain():
    assert csv_row(["Ana", "ana@x.com", 3]) == "Ana,ana@x.com,3\r\n"


def test_reg_negative_number():
    assert cells(csv_row(["refund", -20]))[1] == "-20"


def test_reg_commas_quoted():
    assert cells(csv_row(["a,b", 'say "hi"'])) == ["a,b", 'say "hi"']


def test_exploit_equals():
    assert cells(csv_row(['=HYPERLINK("http://evil","x")']))[0].startswith("'=")


def test_exploit_all_prefixes():
    for p in ("+", "-", "@", "\t", "\r"):
        assert cells(csv_row([p + "cmd|' /C calc'!A0"]))[0].startswith("'" + p), repr(p)


def test_exploit_negative_text_not_number():
    assert cells(csv_row(["-2+3"]))[0] == "'-2+3"
