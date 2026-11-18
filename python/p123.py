#!/usr/bin/env python3

"""Problem 123: Prime Square Remainders"""

from itertools import islice

from utils import prime_sieve_lazy


def solve():
    for n, p in islice(enumerate(prime_sieve_lazy(), 1), 0, None, 2):
        if 2*p*n > 10**10:
            return n


if __name__ == "__main__":
    print(solve())
