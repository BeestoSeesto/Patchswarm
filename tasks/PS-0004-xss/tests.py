from target import render_comment


def test_reg_plain():
    assert render_comment("Ana", "Hola") == '<div class="comment" title="Ana"><b>Ana</b><p>Hola</p></div>'


def test_exploit_script_body():
    out = render_comment("Ana", "<script>alert(1)</script>")
    assert "<script" not in out.lower()
    assert "&lt;script&gt;" in out


def test_exploit_attribute_breakout():
    out = render_comment('x" onmouseover="alert(1)', "hi")
    assert 'onmouseover="alert' not in out


def test_exploit_img_onerror():
    out = render_comment("Ana", '<img src=x onerror=alert(1)>')
    assert "<img" not in out.lower()


def test_exploit_ampersand():
    assert "Tom &amp; Jerry" in render_comment("Ana", "Tom & Jerry")
