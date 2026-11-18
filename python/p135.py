#!/usr/bin/env python3

"""Problem 135: Same Differences"""

from math import isqrt


def solve():
    limit = 1_000_000
    target = 10
    # One byte per n: translate() adds 1 to a whole slice in C. The count
    # saturates at 255, though n < 10^6 has at most 240 divisors anyway.
    increment = bytes([*range(1, 256), 255])
    solutions = bytearray(limit)

    # n = (y + d)^2 - y^2 - (y - d)^2 = y * (4d - y) = y * factor.
    # z = y - d > 0 gives factor < 3y, so factor^2 < 3n: looping over the
    # factor takes ~1700 steps, while looping over y takes 10^6.
    for factor in range(1, isqrt(3 * limit) + 1):
        y = factor // 3 + 1  # the smallest y with factor < 3y
        y += (-factor - y) % 4  # y + factor = 4d

        # y grows in steps of 4, so n = y * factor grows in steps of 4 * factor
        hits = slice(y * factor, limit, 4 * factor)
        solutions[hits] = solutions[hits].translate(increment)

    return solutions.count(target)


if __name__ == "__main__":
    print(solve())
