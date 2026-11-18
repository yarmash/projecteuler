#!/usr/bin/env python3

"""Problem 10: Summation of Primes"""

from utils import prime_sieve


def solve():
    lim = 2000000
    return sum(prime_sieve(lim))


if __name__ == "__main__":
    print(solve())
