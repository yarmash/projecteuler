#!/usr/bin/env python3

"""Problem 45: Triangular, Pentagonal, and Hexagonal"""

from utils import hexagonal_numbers, is_pentagonal


def solve():
    cnt = 0

    for num in hexagonal_numbers():
        if is_pentagonal(num):  # Every hexagonal number is a triangular number
            cnt += 1
            if cnt == 3:
                return num


if __name__ == "__main__":
    print(solve())
