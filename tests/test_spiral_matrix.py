from helpers import load_solution

PATH = "54-spiral-matrix/spiral-matrix.py"


def test_examples():
    sol = load_solution(PATH)
    assert sol.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert sol.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]


def test_shapes():
    sol = load_solution(PATH)
    assert sol.spiralOrder([[1]]) == [1]
    assert sol.spiralOrder([[1, 2, 3]]) == [1, 2, 3]
    assert sol.spiralOrder([[1], [2], [3]]) == [1, 2, 3]
    assert sol.spiralOrder([[1, 2], [3, 4]]) == [1, 2, 4, 3]
    assert sol.spiralOrder([[1, 2], [3, 4], [5, 6]]) == [1, 2, 4, 6, 5, 3]
    assert sol.spiralOrder([]) == []
