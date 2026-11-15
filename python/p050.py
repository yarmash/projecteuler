#!/usr/bin/env python3

"""Problem 50: Consecutive Prime Sum"""

from itertools import accumulate, islice
from operator import sub

from utils import prime_sieve


def main():
    lim = 1_000_000
    primes = prime_sieve(lim)
    primes_set = frozenset(primes)

    # find the longest possible window
    prefix_sum = max_length = 0
    for p in primes:
        if prefix_sum + p >= lim:
            break
        prefix_sum += p
        max_length += 1

    for length in range(max_length, 0, -1):
        # Sliding a window adds the prime entering it and drops the one leaving
        deltas = map(sub, islice(primes, length, None), primes)
        for total in accumulate(deltas, initial=prefix_sum):
            if total >= lim:
                break
            if total in primes_set:
                return total

        # Shorten the prefix for the next length
        prefix_sum -= primes[length - 1]


if __name__ == "__main__":
    print(main())
