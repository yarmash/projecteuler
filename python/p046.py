#!/usr/bin/env python3

"""Problem 46: Goldbach's Other Conjecture"""

from utils import is_prime


def solve():
    primes = {2}
    n = 3

    while True:
        if is_prime(n):
            primes.add(n)
        else:
            i = 1
            while 2*i*i < n:
                if n - 2*i*i in primes:
                    break
                i += 1
            else:
                return n
        n += 2

if __name__ == "__main__":
    print(solve())
