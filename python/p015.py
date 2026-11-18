#!/usr/bin/env python3

"""Problem 15: Lattice Paths"""

from math import comb


def solve():
    size = 20
    return comb(size+size, size)


if __name__ == '__main__':
    print(solve())
