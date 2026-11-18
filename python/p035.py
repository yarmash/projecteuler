#!/usr/bin/env python3

"""Problem 35: Circular Primes"""

from itertools import product, repeat

from utils import is_prime


def rotations(n):
    """
    Generate rotations of a number (including the number itself).
    May produce duplicates.
    """

    # this is faster than using math.log10()
    k = 5 if n > 100000 else \
        4 if n > 10000 else \
        3 if n > 1000 else \
        2 if n > 100 else \
        1 if n > 10 else \
        0

    for _ in repeat(None, k+1):
        n = 10**k * (n % 10) + n // 10
        yield n


def solve():
    cnt = 2  # 2 and 5

    # Every digit of a circular prime ends one of its rotations, so all the
    # others are made of the digits 1, 3, 7 and 9
    for ndigits in range(1, 7):
        for digits in product("1379", repeat=ndigits):
            if all(map(is_prime, rotations(int("".join(digits))))):
                cnt += 1
    return cnt


if __name__ == "__main__":
    print(solve())
