from helpers import load_solution

PATH = "695-max-area-of-island/max-area-of-island.py"


def test_examples():
    sol = load_solution(PATH)
    grid = [
        [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
        [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
        [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
    ]
    assert sol.maxAreaOfIsland(grid) == 6
    assert sol.maxAreaOfIsland([[0, 0, 0, 0, 0, 0, 0, 0]]) == 0


def test_edges():
    sol = load_solution(PATH)
    assert sol.maxAreaOfIsland([[1]]) == 1
    assert sol.maxAreaOfIsland([[0]]) == 0
    assert sol.maxAreaOfIsland([[1, 1], [1, 1]]) == 4
    assert sol.maxAreaOfIsland([[1, 0], [0, 1]]) == 1  # diagonals do not connect
    assert sol.maxAreaOfIsland([[1, 0, 1, 1]]) == 2
