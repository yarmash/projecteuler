from p075 import solve


def test_example():
    # 12 cm is the smallest length with exactly one solution; the statement
    # lists six such lengths up to 48 cm
    assert solve(11) == 0
    assert solve(12) == 1
    assert solve(48) == 6
