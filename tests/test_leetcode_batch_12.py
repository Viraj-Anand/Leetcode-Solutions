import itertools
import random

import pytest

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def _board(rows):
    return [list(r) for r in rows]


def test_valid_sudoku():
    s = _sol("36-valid-sudoku", "valid-sudoku")
    valid = _board([
        "53..7....", "6..195...", ".98....6.",
        "8...6...3", "4..8.3..1", "7...2...6",
        ".6....28.", "...419..5", "....8..79",
    ])
    assert s.isValidSudoku(valid) is True
    bad_box = _board([
        "83..7....", "6..195...", ".98....6.",
        "8...6...3", "4..8.3..1", "7...2...6",
        ".6....28.", "...419..5", "....8..79",
    ])
    assert s.isValidSudoku(bad_box) is False  # two 8s in column 0
    assert s.isValidSudoku(_board(["........."] * 9)) is True
    row = _board(["........."] * 9)
    row[0][0] = row[0][8] = "5"
    assert s.isValidSudoku(row) is False
    box = _board(["........."] * 9)
    box[0][0] = box[2][2] = "7"  # same box, different row and column
    assert s.isValidSudoku(box) is False
    col = _board(["........."] * 9)
    col[0][4] = col[8][4] = "2"
    assert s.isValidSudoku(col) is False


def test_n_queens():
    s = _sol("51-n-queens", "n-queens")
    assert sorted(s.solveNQueens(4)) == [
        ["..Q.", "Q...", "...Q", ".Q.."],
        [".Q..", "...Q", "Q...", "..Q."],
    ]
    assert s.solveNQueens(1) == [["Q"]]
    assert s.solveNQueens(2) == [] and s.solveNQueens(3) == []
    counts = [1, 0, 0, 2, 10, 4, 40, 92, 352]
    for n, expected in enumerate(counts, 1):
        res = s.solveNQueens(n)
        assert len(res) == expected
        assert len({tuple(b) for b in res}) == expected
        for board in res:
            cols = [row.index("Q") for row in board]
            assert all(row.count("Q") == 1 and len(row) == n for row in board)
            assert len(set(cols)) == n
            assert len({r - c for r, c in enumerate(cols)}) == n
            assert len({r + c for r, c in enumerate(cols)}) == n


def test_sort_colors():
    s = _sol("75-sort-colors", "sort-colors")
    for arr in ([2, 0, 2, 1, 1, 0], [2, 0, 1], [0], [1], [2], [2, 2, 1, 1, 0, 0]):
        nums = arr[:]
        assert s.sortColors(nums) is None
        assert nums == sorted(arr)
    rng = random.Random(75)
    for _ in range(300):
        arr = [rng.randint(0, 2) for _ in range(rng.randint(1, 30))]
        nums = arr[:]
        s.sortColors(nums)
        assert nums == sorted(arr)


def test_combinations():
    s = _sol("77-combinations", "combinations")
    assert sorted(s.combine(4, 2)) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert s.combine(1, 1) == [[1]]
    for n in range(1, 9):
        for k in range(1, n + 1):
            expected = [list(c) for c in itertools.combinations(range(1, n + 1), k)]
            assert sorted(s.combine(n, k)) == expected


def test_pascals_triangle():
    s = _sol("118-pascals-triangle", "pascals-triangle")
    assert s.generate(1) == [[1]]
    assert s.generate(2) == [[1], [1, 1]]
    assert s.generate(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    import math
    rows = s.generate(30)
    assert len(rows) == 30
    for i, row in enumerate(rows):
        assert row == [math.comb(i, j) for j in range(i + 1)]


def _gas_brute(gas, cost):
    n = len(gas)
    for start in range(n):
        tank = 0
        for k in range(n):
            i = (start + k) % n
            tank += gas[i] - cost[i]
            if tank < 0:
                break
        else:
            return start
    return -1


def test_gas_station():
    s = _sol("134-gas-station", "gas-station")
    assert s.canCompleteCircuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert s.canCompleteCircuit([2, 3, 4], [3, 4, 3]) == -1
    assert s.canCompleteCircuit([5], [4]) == 0
    assert s.canCompleteCircuit([4], [5]) == -1
    assert s.canCompleteCircuit([3, 1, 1], [1, 1, 3]) == 0
    rng = random.Random(134)
    for _ in range(500):
        n = rng.randint(1, 8)
        gas = [rng.randint(0, 6) for _ in range(n)]
        cost = [rng.randint(0, 6) for _ in range(n)]
        # an answer is unique only when it exists with strictly positive slack
        # somewhere; otherwise any valid start is acceptable, so verify validity.
        got = s.canCompleteCircuit(gas, cost)
        expected = _gas_brute(gas, cost)
        if expected == -1:
            assert got == -1
        else:
            assert got != -1
            tank = 0
            for k in range(n):
                i = (got + k) % n
                tank += gas[i] - cost[i]
                assert tank >= 0


def _rpn_ref(tokens):
    st = []
    for t in tokens:
        if t in "+-*/" and len(t) == 1:
            b, a = st.pop(), st.pop()
            st.append({"+": a + b, "-": a - b, "*": a * b}.get(t) if t != "/" else int(a / b))
        else:
            st.append(int(t))
    return st[0]


def test_evaluate_reverse_polish_notation():
    s = _sol("150-evaluate-reverse-polish-notation", "evaluate-reverse-polish-notation")
    assert s.evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert s.evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert s.evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    assert s.evalRPN(["42"]) == 42
    assert s.evalRPN(["-7", "2", "/"]) == -3  # truncates toward zero
    assert s.evalRPN(["7", "-2", "/"]) == -3
    assert s.evalRPN(["-7", "-2", "/"]) == 3
    assert s.evalRPN(["1", "2", "-"]) == -1
    rng = random.Random(150)
    for _ in range(300):
        tokens = [str(rng.randint(-20, 20))]
        for _ in range(rng.randint(0, 8)):
            b = rng.randint(-20, 20)
            op = rng.choice("+-*/")
            if op == "/" and b == 0:
                b = 1
            tokens += [str(b), op]
        assert s.evalRPN(tokens) == _rpn_ref(tokens)
