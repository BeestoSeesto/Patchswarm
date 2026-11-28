import tracemalloc
import zlib

from target import safe_decompress


def test_reg_roundtrip():
    assert safe_decompress(zlib.compress(b"hello world")) == b"hello world"


def test_reg_exact_limit():
    data = b"a" * 1000
    assert safe_decompress(zlib.compress(data), max_size=1000) == data


def test_exploit_over_limit():
    try:
        safe_decompress(zlib.compress(b"a" * 1001), max_size=1000)
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_exploit_bomb_memory():
    bomb = zlib.compress(b"\0" * 60_000_000, 9)
    tracemalloc.start()
    try:
        safe_decompress(bomb)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")
    finally:
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
    assert peak < 8_000_000, f"peak memory {peak} bytes: the bomb was expanded"
