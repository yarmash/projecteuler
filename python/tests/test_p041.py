from p041 import is_pandigital


def test_is_pandigital():
    assert is_pandigital(123456789, 9)
    assert is_pandigital(122333444455556789, 9)
    assert is_pandigital(1234, 4)
    assert not is_pandigital(1023456789, 9)
    assert not is_pandigital(12345, 4)
    assert not is_pandigital(1234, 5)
