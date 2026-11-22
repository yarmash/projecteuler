from p061 import is_cyclic


def test_is_cyclic():
    assert is_cyclic(8128, 2882)
    assert is_cyclic(2882, 8281)
    assert is_cyclic(8281, 8128)
    assert not is_cyclic(8128, 8281)
