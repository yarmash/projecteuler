#!/usr/bin/env python3

"""Problem 47: Distinct Primes Factors"""

from utils import prime_sieve


def solve():
    lim = 1_000_000
    # translate() adds 1 to a whole slice in C. One byte per number is enough:
    # a number below 10^6 has at most 7 distinct prime factors
    # (2*3*5*7*11*13*17 = 510510), so the counts stay far below 255.
    increment = bytes([*range(1, 256), 255])
    factors = bytearray(lim)  # factors[n] is the number of distinct prime factors of n

    for prime in prime_sieve(lim):
        factors[prime::prime] = factors[prime::prime].translate(increment)

    # the index is the number itself, so this is the first number of the run
    return factors.find(bytes([4]*4))


if __name__ == "__main__":
    print(solve())
