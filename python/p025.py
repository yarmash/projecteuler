#!/usr/bin/env python3

"""Problem 25: 1000-digit Fibonacci Number"""

def main():
    a, b, cnt = 1, 2, 3

    # too big for the compiler to fold, so inlined it'd be recomputed every iteration
    lim = 10**999

    while b < lim:
        a, b, cnt = b, a+b, cnt+1

    return cnt

if __name__ == "__main__":
    print(main())
