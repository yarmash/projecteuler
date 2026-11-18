#!/usr/bin/env python3

"""Problem 67: Maximum Path Sum II"""

# This is a more difficult version of Problem 18.
import p018
from utils import get_path


def solve():
    with get_path("data", "triangle.txt").open() as data_file:
        triangle = [[int(d) for d in line.split()] for line in data_file]

    return p018.solve(triangle)


if __name__ == "__main__":
    print(solve())
