from p103 import is_special_sum_set


def test_example():
    assert is_special_sum_set([1])
    assert is_special_sum_set([1, 2])
    assert is_special_sum_set([2, 3, 4])
    assert is_special_sum_set([3, 5, 6, 7])
    assert is_special_sum_set([6, 9, 11, 12, 13])
    assert is_special_sum_set([11, 17, 20, 22, 23, 24])
    assert is_special_sum_set([11, 18, 19, 20, 22, 25])
    assert is_special_sum_set([157, 150, 164, 119, 79, 159, 161, 139, 158])
    assert not is_special_sum_set([81, 88, 75, 42, 87, 84, 86, 65])
