import random

from helpers import build_tree, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_construct_the_rectangle():
    s = _sol("492-construct-the-rectangle", "construct-the-rectangle")
    assert s.constructRectangle(4) == [2, 2]
    assert s.constructRectangle(37) == [37, 1]
    assert s.constructRectangle(122122) == [427, 286]
    assert s.constructRectangle(1) == [1, 1]
    for a in range(1, 400):
        l, w = s.constructRectangle(a)
        best = min((a // x - x for x in range(1, a + 1) if a % x == 0 and a // x >= x))
        assert l * w == a and l >= w and l - w == best
    assert s.constructRectangle(10 ** 7) == [3200, 3125]


def test_teemo_attacking():
    s = _sol("495-teemo-attacking", "teemo-attacking")
    assert s.findPoisonedDuration([1, 4], 2) == 4
    assert s.findPoisonedDuration([1, 2], 2) == 3
    assert s.findPoisonedDuration([5], 3) == 3
    assert s.findPoisonedDuration([1, 2, 3], 0) == 0
    rng = random.Random(1)
    for _ in range(50):
        ts = sorted(rng.randint(0, 30) for _ in range(rng.randint(1, 8)))
        d = rng.randint(0, 6)
        covered = {t + k for t in ts for k in range(d)}
        assert s.findPoisonedDuration(ts, d) == len(covered)


def test_next_greater_element_i():
    s = _sol("496-next-greater-element-i", "next-greater-element-i")
    assert s.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert s.nextGreaterElement([2, 4], [1, 2, 3, 4]) == [3, -1]
    rng = random.Random(2)
    for _ in range(50):
        n2 = rng.sample(range(30), rng.randint(1, 10))
        n1 = rng.sample(n2, rng.randint(1, len(n2)))
        exp = []
        for x in n1:
            i = n2.index(x)
            exp.append(next((y for y in n2[i + 1:] if y > x), -1))
        assert s.nextGreaterElement(n1, n2) == exp


def test_diagonal_traverse():
    s = _sol("498-diagonal-traverse", "diagonal-traverse")
    assert s.findDiagonalOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 4, 7, 5, 3, 6, 8, 9]
    assert s.findDiagonalOrder([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    assert s.findDiagonalOrder([[1, 2, 3, 4]]) == [1, 2, 3, 4]
    assert s.findDiagonalOrder([[1], [2], [3]]) == [1, 2, 3]
    assert s.findDiagonalOrder([[5]]) == [5]
    for m, n in [(2, 5), (5, 2), (3, 4), (4, 3)]:
        mat = [[i * n + j for j in range(n)] for i in range(m)]
        got = s.findDiagonalOrder(mat)
        assert sorted(got) == list(range(m * n))
        # consecutive cells are diagonal neighbours or start of a new diagonal
        key = [(i + j) for v in got for i, j in [divmod(v, n)]]
        assert key == sorted(key)


def test_keyboard_row():
    s = _sol("500-keyboard-row", "keyboard-row")
    assert s.findWords(["Hello", "Alaska", "Dad", "Peace"]) == ["Alaska", "Dad"]
    assert s.findWords(["omk"]) == []
    assert s.findWords(["adsdf", "sfd"]) == ["adsdf", "sfd"]
    assert s.findWords(["QWERTY", "zxcV", "Zq"]) == ["QWERTY", "zxcV"]


def test_relative_ranks():
    s = _sol("506-relative-ranks", "relative-ranks")
    assert s.findRelativeRanks([5, 4, 3, 2, 1]) == ["Gold Medal", "Silver Medal", "Bronze Medal", "4", "5"]
    assert s.findRelativeRanks([10, 3, 8, 9, 4]) == ["Gold Medal", "5", "Bronze Medal", "Silver Medal", "4"]
    assert s.findRelativeRanks([7]) == ["Gold Medal"]
    assert s.findRelativeRanks([1, 2]) == ["Silver Medal", "Gold Medal"]


def test_find_bottom_left_tree_value():
    s = _sol("513-find-bottom-left-tree-value", "find-bottom-left-tree-value")
    assert s.findBottomLeftValue(build_tree([2, 1, 3])) == 1
    assert s.findBottomLeftValue(build_tree([1, 2, 3, 4, None, 5, 6, None, None, 7])) == 7
    assert s.findBottomLeftValue(build_tree([9])) == 9
    assert s.findBottomLeftValue(build_tree([1, None, 2, None, 3])) == 3
    assert s.findBottomLeftValue(build_tree([1, 2, 3, None, 4, 5])) == 4


def test_find_largest_value_in_each_tree_row():
    s = _sol("515-find-largest-value-in-each-tree-row", "find-largest-value-in-each-tree-row")
    assert s.largestValues(build_tree([1, 3, 2, 5, 3, None, 9])) == [1, 3, 9]
    assert s.largestValues(build_tree([1, 2, 3])) == [1, 3]
    assert s.largestValues(None) == []
    assert s.largestValues(build_tree([-5, -9, -7])) == [-5, -7]
