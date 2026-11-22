from p096 import solve_puzzle


def test_example():
    # the grid the statement works through, also the first one in sudoku.txt
    grid = ["003020600",
            "900305001",
            "001806400",
            "008102900",
            "700000008",
            "006708200",
            "002609500",
            "800203009",
            "005010300"]

    assert solve_puzzle(grid) == 483
