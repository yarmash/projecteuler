from p040 import digit


def test_example():
    # 0.123456789101112...
    assert digit(1) == 1
    assert digit(11) == 0
    assert digit(12) == 1
