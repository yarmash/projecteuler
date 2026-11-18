#!/usr/bin/env python3

"""Problem 5: Smallest Multiple"""

from math import lcm


def solve():
    return lcm(*range(1, 21))


if __name__ == "__main__":
    print(solve())
