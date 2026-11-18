#!/usr/bin/env python3

"""Problem 29: Distinct Powers"""

def solve():
    return len({a**b for a in range(2, 101) for b in range(2, 101)})

if __name__ == "__main__":
    print(solve())
