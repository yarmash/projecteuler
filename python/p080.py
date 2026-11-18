#!/usr/bin/env python3

"""Problem 80: Square Root Digital Expansion"""

from math import isqrt

from utils import sum_digits


def solve():

    total = 0

    for num in range(2, 100):
        if num not in {4, 9, 16, 25, 36, 49, 64, 81}:
            root = isqrt(num * (10**2)**99)
            total += sum_digits(root)
    return total


if __name__ == "__main__":
    print(solve())
