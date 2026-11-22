import p108


def test_example():
    # p110 keeps the tuple inside solve(), so the test repeats it
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)

    assert p108.solve(100, primes) == 1260
