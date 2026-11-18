#!/usr/bin/env python3

"""Problem 26: Reciprocal Cycles"""

from utils import is_prime, prime_factors


def is_primitive_root(k, n):
    factors = prime_factors(n-1)
    return all(pow(k, (n-1)//f[0], n) > 1 for f in factors)


def solve():

    for n in range(999, 1, -2):
        if is_prime(n) and is_primitive_root(10, n):
            return n

if __name__ == "__main__":
    print(solve())
