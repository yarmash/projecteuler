#!/usr/bin/env python3

"""Problem 25: 1000-digit Fibonacci Number"""

from math import ceil, log10, sqrt


def solve():
    # F(n) is φ^n / √5 rounded to the nearest integer, so
    # F(n) >= 10^999 once n*log10(φ) - log10(√5) >= 999
    φ = (1 + sqrt(5)) / 2
    return ceil((999 + log10(sqrt(5))) / log10(φ))


if __name__ == "__main__":
    print(solve())
