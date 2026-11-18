#!/usr/bin/env python3

"""Problem 69: Totient Maximum"""

from utils import prime_sieve_lazy


def solve():
    lim = 1000000
    res = 1

    for prime in prime_sieve_lazy():
        if res*prime > lim:
            break
        res *= prime

    return res

if __name__ == "__main__":
    print(solve())
