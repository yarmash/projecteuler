#!/usr/bin/env python3

"""Problem 50: Consecutive Prime Sum"""

from itertools import count

from utils import is_prime, prime_sieve_lazy


def solve():
    lim = 1_000_000

    primes = prime_sieve_lazy()

    # find the longest possible window
    prefix_sums = [0]
    while prefix_sums[-1] < lim:
        prefix_sums.append(prefix_sums[-1] + next(primes))
    max_length = len(prefix_sums) - 2  # excluding the leading 0 and the sum that reached lim

    for length in range(max_length, 0, -1):
        for start in count():
            end = start + length
            if end == len(prefix_sums):
                prefix_sums.append(prefix_sums[-1] + next(primes))
            total = prefix_sums[end] - prefix_sums[start]
            if total >= lim:
                break
            if is_prime(total):
                return total


if __name__ == "__main__":
    print(solve())
