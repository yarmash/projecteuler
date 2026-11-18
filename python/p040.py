#!/usr/bin/env python3

"""Problem 40: Champernowne's Constant"""

from math import prod


def digit(n):
    """Return the nth digit of the fractional part"""

    # skip the 9 one-digit numbers, the 90 two-digit ones and so on
    length = first = 1
    while n > 9 * first * length:
        n -= 9 * first * length
        length += 1
        first *= 10

    offset, idx = divmod(n - 1, length)
    return int(str(first + offset)[idx])


def solve():
    return prod(digit(10**x) for x in range(7))


if __name__ == "__main__":
    print(solve())
