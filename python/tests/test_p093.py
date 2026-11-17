from p093 import calc_consecutive


def test_calc_consecutive():
    assert calc_consecutive(set(range(2, 10))) == 0
    assert calc_consecutive(set(range(1, 10))) == 9
    assert calc_consecutive({1, 2, 3, 4, 6, 7, 8, 9}) == 4
