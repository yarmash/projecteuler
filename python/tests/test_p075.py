from p075 import main


def test_example():
    # 12 cm is the smallest length with exactly one solution; the statement
    # lists six such lengths up to 48 cm
    assert main(11) == 0
    assert main(12) == 1
    assert main(48) == 6
