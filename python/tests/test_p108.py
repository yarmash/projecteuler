from p108 import num_of_divisors, solve


def test_example():
    assert solve(2) == 4


def test_num_of_divisors():
    assert num_of_divisors([[2, 2]]) == 5
