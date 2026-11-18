#!/usr/bin/env python3

"""Problem 48: Self Powers"""

def solve():
    return sum([pow(i, i, 10**10) for i in range(1, 1001)]) % 10**10

if __name__ == "__main__":
    print(solve())
