#!/usr/bin/env python3

"""Problem 37: Truncatable Primes"""

from utils import is_prime


def is_left_truncatable(p):
    m = 10
    while m < p:
        if not is_prime(p % m):
            return False
        m *= 10
    return True


def solve():
    res = 0
    primes = (2, 3, 5, 7)

    # there are only 83 right-truncatable primes, so the loop ends on its own
    while primes:
        candidates = [10*p + d for p in primes for d in (1, 3, 7, 9)]
        primes = tuple(filter(is_prime, candidates))
        res += sum(filter(is_left_truncatable, primes))

    return res


if __name__ == "__main__":
    print(solve())
