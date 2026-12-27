import itertools
import random

from helpers import build_tree, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_n_queens_ii():
    s = _sol("52-n-queens-ii", "n-queens-ii")
    assert [s.totalNQueens(n) for n in range(1, 9)] == [1, 0, 0, 2, 10, 4, 40, 92]
    assert s.totalNQueens(9) == 352


def test_subsets_ii():
    s = _sol("90-subsets-ii", "subsets-ii")
    assert sorted(s.subsetsWithDup([1, 2, 2])) == [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    assert s.subsetsWithDup([0]) == [[], [0]]
    nums = [2, 1, 2, 1, 3]
    got = s.subsetsWithDup(nums)
    expected = {tuple(sorted(c)) for r in range(len(nums) + 1) for c in itertools.combinations(nums, r)}
    assert len(got) == len(expected)
    assert {tuple(g) for g in got} == expected


def test_binary_tree_paths():
    s = _sol("257-binary-tree-paths", "binary-tree-paths")
    assert sorted(s.binaryTreePaths(build_tree([1, 2, 3, None, 5]))) == ["1->2->5", "1->3"]
    assert s.binaryTreePaths(build_tree([1])) == ["1"]
    assert s.binaryTreePaths(build_tree([-1, -2])) == ["-1->-2"]
    assert s.binaryTreePaths(None) == []


def test_four_sum_ii():
    s = _sol("454-4sum-ii", "4sum-ii")
    assert s.fourSumCount([1, 2], [-2, -1], [-1, 2], [0, 2]) == 2
    assert s.fourSumCount([0], [0], [0], [0]) == 1
    assert s.fourSumCount([1], [1], [1], [1]) == 0
    rng = random.Random(3)
    for _ in range(20):
        arrs = [[rng.randint(-3, 3) for _ in range(5)] for _ in range(4)]
        brute = sum(1 for t in itertools.product(*arrs) if sum(t) == 0)
        assert s.fourSumCount(*arrs) == brute


def test_can_place_flowers():
    s = _sol("605-can-place-flowers", "can-place-flowers")
    assert s.canPlaceFlowers([1, 0, 0, 0, 1], 1) is True
    assert s.canPlaceFlowers([1, 0, 0, 0, 1], 2) is False
    assert s.canPlaceFlowers([0], 1) is True
    assert s.canPlaceFlowers([1], 0) is True
    assert s.canPlaceFlowers([1], 1) is False
    assert s.canPlaceFlowers([0, 0, 0, 0, 0], 3) is True
    assert s.canPlaceFlowers([0, 0], 1) is True
    assert s.canPlaceFlowers([0, 0], 2) is False
    bed = [1, 0, 0, 0, 1]
    s.canPlaceFlowers(bed, 1)
    assert bed == [1, 0, 0, 0, 1]


def test_non_decreasing_array():
    s = _sol("665-non-decreasing-array", "non-decreasing-array")
    assert s.checkPossibility([4, 2, 3]) is True
    assert s.checkPossibility([4, 2, 1]) is False
    assert s.checkPossibility([3, 4, 2, 3]) is False
    assert s.checkPossibility([5, 7, 1, 8]) is True
    assert s.checkPossibility([1]) is True
    assert s.checkPossibility([2, 1]) is True
    rng = random.Random(5)
    for _ in range(300):
        a = [rng.randint(0, 5) for _ in range(rng.randint(1, 7))]
        ok = any(
            all(b[i] <= b[i + 1] for i in range(len(b) - 1))
            for b in [a] + [a[:i] + [v] + a[i + 1:] for i in range(len(a)) for v in range(-1, 7)]
        )
        assert s.checkPossibility(a) is ok, a


def test_find_pivot_index():
    s = _sol("724-find-pivot-index", "find-pivot-index")
    assert s.pivotIndex([1, 7, 3, 6, 5, 6]) == 3
    assert s.pivotIndex([1, 2, 3]) == -1
    assert s.pivotIndex([2, 1, -1]) == 0
    assert s.pivotIndex([0]) == 0
    assert s.pivotIndex([0, 0, 0]) == 0


def test_min_cost_climbing_stairs():
    s = _sol("746-min-cost-climbing-stairs", "min-cost-climbing-stairs")
    assert s.minCostClimbingStairs([10, 15, 20]) == 15
    assert s.minCostClimbingStairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6
    assert s.minCostClimbingStairs([0, 0]) == 0
    assert s.minCostClimbingStairs([5, 3]) == 3
