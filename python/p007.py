#!/usr/bin/env python3

"""Problem 7: 10 001st Prime"""

from utils import prime_sieve_lazy


def solve():
    for count, prime in enumerate(prime_sieve_lazy(), 1):
        if count == 10001:
            return prime

if __name__ == "__main__":
    print(solve())
