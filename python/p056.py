#!/usr/bin/env python3

"""Problem 56: Powerful Digit Sum"""

from utils import sum_digits


def solve():
    return max(sum_digits(a**b) for a in range(100) for b in range(100))


if __name__ == "__main__":
    print(solve())
