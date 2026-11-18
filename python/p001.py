#!/usr/bin/env python3

"""Problem 1: Multiples of 3 or 5"""

from utils import arithmetic_series


def solve():
    lim = 999
    return (arithmetic_series(3, lim//3*3, lim//3) +
            arithmetic_series(5, lim//5*5, lim//5) -
            arithmetic_series(15, lim//15*15, lim//15))

if __name__ == "__main__":
    print(solve())
