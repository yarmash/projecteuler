#!/usr/bin/env python3

"""Problem 16: Power Digit Sum"""

from utils import sum_digits


def solve():
    return sum_digits(2**1000)


if __name__ == "__main__":
    print(solve())
