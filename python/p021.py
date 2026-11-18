#!/usr/bin/env python3

"""Problem 21: Amicable Numbers"""

from utils import pdsums_sieve


def solve():
    limit = 10_000
    dsums = pdsums_sieve(limit)
    asum = 0

    for i in range(2, limit):
        if limit > dsums[i] != i == dsums[dsums[i]]:
            asum += i + dsums[i]

            dsums[dsums[i]] = 0
    return asum

if __name__ == "__main__":
    print(solve())
