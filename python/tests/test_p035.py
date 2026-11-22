from p035 import rotations
from utils import is_prime


def test_example():
    assert set(rotations(197)) == {719, 971, 197}

    # the thirteen below 100, by the statement's definition of a circular prime
    circular = [n for n in range(100) if all(map(is_prime, rotations(n)))]
    assert circular == [2, 3, 5, 7, 11, 13, 17, 31, 37, 71, 73, 79, 97]
