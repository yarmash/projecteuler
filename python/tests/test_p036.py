from p036 import palindromes


def test_example():
    # 585 = 1001001001 in base 2, an even number of digits
    assert 585 in palindromes(False, lim=1000)
