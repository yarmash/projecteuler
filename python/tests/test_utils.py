"""This module contains tests for the utils module."""

from itertools import islice

from utils import (  # isort:skip
    arithmetic_series,
    hexagonal_numbers,
    is_palindrome,
    is_pandigital,
    is_pentagonal,
    is_prime,
    is_square,
    nth_pentagonal,
    num_of_divisors,
    sum_digits,
)


def test_arithmetic_series():
    assert arithmetic_series(1, 100, 100) == 5050
    assert arithmetic_series(2, 100, 50) == 2550


def test_is_pentagonal():
    assert is_pentagonal(1)
    assert not is_pentagonal(2)
    assert is_pentagonal(5)
    assert not is_pentagonal(15)

    n = 10**15
    p = nth_pentagonal(n)
    assert is_pentagonal(p)
    assert not is_pentagonal(p + 2)


def test_is_prime():
    assert not is_prime(1)
    assert is_prime(2)
    assert is_prime(15485863)


def test_is_square():
    assert is_square(4)
    assert not is_square(8)
    x = 12345678987654321234567 ** 2
    assert is_square(x)
    assert not is_square(x + 2)


def test_hexagonal_numbers():
    assert list(islice(hexagonal_numbers(), 20)) == [
        1, 6, 15, 28, 45, 66, 91, 120, 153, 190, 231, 276, 325, 378, 435, 496,
        561, 630, 703, 780]


def test_is_pandigital():
    assert is_pandigital(923456781)
    assert not is_pandigital(12345678)
    assert not is_pandigital(102345678)
    assert not is_pandigital(1023456789)


def test_sum_digits():
    assert sum_digits(0) == 0
    assert sum_digits(1) == 1
    assert sum_digits(1000) == 1
    assert sum_digits(1234567890) == 45


def test_num_of_divisors():
    assert [num_of_divisors(x) for x in range(1, 17)] == [
        1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2, 6, 2, 4, 4, 5]


def test_is_palindrome():
    assert is_palindrome(1)
    assert not is_palindrome(10)
    assert is_palindrome(101)
    assert not is_palindrome(int("10", base=2), base=2)
    assert is_palindrome(int("101", base=2), base=2)
    assert not is_palindrome(int("123", base=4), base=4)
    assert is_palindrome(int("12321", base=4), base=4)
