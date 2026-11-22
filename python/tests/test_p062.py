from p062 import solve


def test_example():
    # 41063625 = 345**3, the smallest cube with exactly three cube permutations
    assert solve(3) == 41063625
