#!/usr/bin/env python3

"""Problem 75: Singular Integer Right Triangles"""

from math import gcd, sqrt


def main():
    limit = 1_500_000
    increment = bytes([*range(1, 256), 255])  # a counter that reaches 255 stays there
    perimeters = bytearray(limit + 1)

    for m in range(2, int(sqrt(limit>>1))):
        for n in range(2 if m&1 else 1, m, 2):
            if gcd(m, n) == 1:
                p = 2*m*(m+n)  # a + b + c
                if p <= limit:
                    # translate() adds 1 to a whole slice in C
                    perimeters[p::p] = perimeters[p::p].translate(increment)
    return perimeters.count(1)


if __name__ == "__main__":
    print(main())
