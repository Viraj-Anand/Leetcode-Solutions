"""Tests for 47, 63, 108, 110, 112, 221, 437, 1011."""

import random
from itertools import permutations

from helpers import build_tree, chain_tree, inorder, load_solution


def _sol(folder, slug, *args, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=class_name)


def _height(node):
    # Iterative height for possibly deep trees.
    best, stack = 0, [(node, 1)]
    while stack:
        n, d = stack.pop()
        if n is None:
            continue
        best = max(best, d)
        stack.append((n.left, d + 1))
        stack.append((n.right, d + 1))
    return best


def _is_balanced(node):
    # Reference: recursive definition (only used on small trees).
    def h(n):
        if n is None:
            return 0
        lh, rh = h(n.left), h(n.right)
        if lh < 0 or rh < 0 or abs(lh - rh) > 1:
            return -1
        return 1 + max(lh, rh)

    return h(node) >= 0


def test_permutations_ii():
    s = _sol("47-permutations-ii", "permutations-ii")
    assert sorted(s.permuteUnique([1, 1, 2])) == [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    assert len(s.permuteUnique([1, 2, 3])) == 6
    assert s.permuteUnique([5]) == [[5]]
    assert s.permuteUnique([2, 2, 2]) == [[2, 2, 2]]
    rng = random.Random(1)
    for _ in range(60):
        nums = [rng.randint(-3, 3) for _ in range(rng.randint(1, 6))]
        got = s.permuteUnique(nums[:])
        assert len(got) == len(set(map(tuple, got)))
        assert sorted(got) == sorted(map(list, set(permutations(nums))))
    assert len(s.permuteUnique([1, 1, 2, 2, 3, 3, 4, 4])) == 2520


def test_unique_paths_ii():
    s = _sol("63-unique-paths-ii", "unique-paths-ii")
    assert s.uniquePathsWithObstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert s.uniquePathsWithObstacles([[0, 1], [0, 0]]) == 1
    assert s.uniquePathsWithObstacles([[1]]) == 0
    assert s.uniquePathsWithObstacles([[0]]) == 1
    assert s.uniquePathsWithObstacles([[1, 0]]) == 0  # blocked start
    assert s.uniquePathsWithObstacles([[0, 1]]) == 0  # blocked end
    assert s.uniquePathsWithObstacles([[0, 0], [1, 1]]) == 0
    assert s.uniquePathsWithObstacles([[0, 0, 0, 0]]) == 1
    assert s.uniquePathsWithObstacles([[0], [0], [0]]) == 1
    assert s.uniquePathsWithObstacles([[0] * 3 for _ in range(3)]) == 6

    def brute(g):
        m, n = len(g), len(g[0])
        memo = {}

        def f(r, c):
            if r >= m or c >= n or g[r][c]:
                return 0
            if r == m - 1 and c == n - 1:
                return 1
            if (r, c) not in memo:
                memo[(r, c)] = f(r + 1, c) + f(r, c + 1)
            return memo[(r, c)]

        return f(0, 0)

    rng = random.Random(2)
    for _ in range(200):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        g = [[int(rng.random() < 0.25) for _ in range(n)] for _ in range(m)]
        assert s.uniquePathsWithObstacles([r[:] for r in g]) == brute(g)


def test_sorted_array_to_bst():
    s = _sol("108-convert-sorted-array-to-binary-search-tree",
             "convert-sorted-array-to-binary-search-tree")
    root = s.sortedArrayToBST([1])
    assert root.val == 1 and root.left is None and root.right is None
    for nums in ([1, 3], [-10, -3, 0, 5, 9]):
        root = s.sortedArrayToBST(nums)
        assert inorder(root) == nums
        assert _is_balanced(root)
    rng = random.Random(3)
    for n in list(range(1, 40)) + [1000, 10000]:
        nums = sorted(rng.sample(range(-10000, 10001), n))
        root = s.sortedArrayToBST(nums)
        assert inorder(root) == nums
        assert _height(root) <= n.bit_length()
    assert _is_balanced(s.sortedArrayToBST(list(range(500))))


def test_balanced_binary_tree():
    s = _sol("110-balanced-binary-tree", "balanced-binary-tree")
    assert s.isBalanced(build_tree([3, 9, 20, None, None, 15, 7])) is True
    assert s.isBalanced(build_tree([1, 2, 2, 3, 3, None, None, 4, 4])) is False
    assert s.isBalanced(build_tree([])) is True
    assert s.isBalanced(build_tree([1])) is True
    assert s.isBalanced(build_tree([1, 2])) is True
    assert s.isBalanced(build_tree([1, 2, None, 3])) is False
    # Subtrees balanced but heights differ by 2 at the root; and a deep-left
    # imbalance that is not at the root.
    assert s.isBalanced(build_tree([1, 2, 3, 4, None, None, None, 5])) is False
    assert s.isBalanced(build_tree([1, 2, 2, 3, None, None, 3, 4, None, None, 4])) is False
    # Deep skewed chains must not hit the recursion limit.
    assert s.isBalanced(chain_tree(list(range(5000)))) is False
    assert s.isBalanced(chain_tree([1, 2])) is True
    rng = random.Random(4)
    for _ in range(300):
        n = rng.randint(0, 14)
        vals = [rng.randint(0, 9)]
        for _ in range(n):
            vals.append(None if rng.random() < 0.3 else rng.randint(0, 9))
        if vals[0] is None:
            continue
        # build_tree skips missing slots under None parents; use as-is.
        t = build_tree(vals)
        assert s.isBalanced(t) is _is_balanced(t)


def test_path_sum():
    s = _sol("112-path-sum", "path-sum")
    t = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    assert s.hasPathSum(t, 22) is True
    assert s.hasPathSum(t, 26) is True  # 5+8+13
    assert s.hasPathSum(t, 18) is True  # 5+8+4+1 = 18
    assert s.hasPathSum(t, 5) is False  # root is not a leaf
    assert s.hasPathSum(t, 9) is False  # 5+4 stops at an internal node
    assert s.hasPathSum(build_tree([1, 2, 3]), 5) is False
    assert s.hasPathSum(build_tree([1, 2, 3]), 3) is True
    assert s.hasPathSum(build_tree([]), 0) is False
    assert s.hasPathSum(build_tree([1]), 1) is True
    assert s.hasPathSum(build_tree([1]), 0) is False
    assert s.hasPathSum(build_tree([1, 2]), 1) is False  # 1 is not a leaf here
    assert s.hasPathSum(build_tree([1, 2]), 3) is True
    assert s.hasPathSum(build_tree([-2, None, -3]), -5) is True
    assert s.hasPathSum(build_tree([-2, None, -3]), -2) is False
    assert s.hasPathSum(chain_tree([1] * 5000), 5000) is True
    assert s.hasPathSum(chain_tree([1] * 5000), 4999) is False


def test_maximal_square():
    s = _sol("221-maximal-square", "maximal-square")
    g = lambda rows: [list(r) for r in rows]
    assert s.maximalSquare(g(["10100", "10111", "11111", "10010"])) == 4
    assert s.maximalSquare(g(["01", "10"])) == 1
    assert s.maximalSquare(g(["0"])) == 0
    assert s.maximalSquare(g(["1"])) == 1
    assert s.maximalSquare(g(["11", "11"])) == 4
    assert s.maximalSquare(g(["1111"])) == 1
    assert s.maximalSquare(g(["1", "1", "1"])) == 1
    assert s.maximalSquare(g(["111", "111", "111"])) == 9
    assert s.maximalSquare(g(["110", "111", "011"])) == 4
    assert s.maximalSquare(g(["000", "000"])) == 0
    assert s.maximalSquare([["1"] * 300 for _ in range(300)]) == 90000

    def brute(rows):
        m, n = len(rows), len(rows[0])
        best = 0
        for r in range(m):
            for c in range(n):
                k = 1
                while r + k <= m and c + k <= n:
                    if all(rows[i][j] == "1" for i in range(r, r + k) for j in range(c, c + k)):
                        best = max(best, k)
                    k += 1
        return best * best

    rng = random.Random(5)
    for _ in range(200):
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        rows = [["1" if rng.random() < 0.7 else "0" for _ in range(n)] for _ in range(m)]
        assert s.maximalSquare([r[:] for r in rows]) == brute(rows)


def test_path_sum_iii():
    s = _sol("437-path-sum-iii", "path-sum-iii")
    t = build_tree([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1])
    assert s.pathSum(t, 8) == 3
    t = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1])
    assert s.pathSum(t, 22) == 3
    assert s.pathSum(build_tree([]), 0) == 0
    assert s.pathSum(build_tree([1]), 1) == 1
    assert s.pathSum(build_tree([1]), 2) == 0
    # Zeros and negatives: every downward segment counts.
    assert s.pathSum(build_tree([0, 0, 0]), 0) == 5
    assert s.pathSum(build_tree([1, -1, None, 1, None, -1]), 0) == 4
    assert s.pathSum(build_tree([1000000000, 1000000000, None, -1000000000]), 1000000000) == 3
    # Deep chain: no recursion-limit crash; n(n+1)/2 segments of zeros.
    assert s.pathSum(chain_tree([0] * 1000), 0) == 1000 * 1001 // 2
    assert s.pathSum(chain_tree([1] * 1000), 3) == 998

    def brute(root, target):
        def from_node(n, acc):
            if n is None:
                return 0
            acc += n.val
            return (acc == target) + from_node(n.left, acc) + from_node(n.right, acc)

        def walk(n):
            if n is None:
                return 0
            return from_node(n, 0) + walk(n.left) + walk(n.right)

        return walk(root)

    rng = random.Random(6)
    for _ in range(300):
        vals = [rng.randint(-4, 4)]
        for _ in range(rng.randint(0, 14)):
            vals.append(None if rng.random() < 0.25 else rng.randint(-4, 4))
        t = build_tree(vals)
        target = rng.randint(-6, 6)
        assert s.pathSum(t, target) == brute(t, target)


def test_ship_within_days():
    s = _sol("1011-capacity-to-ship-packages-within-d-days",
             "capacity-to-ship-packages-within-d-days")
    assert s.shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert s.shipWithinDays([3, 2, 2, 4, 1, 4], 3) == 6
    assert s.shipWithinDays([1, 2, 3, 1, 1], 4) == 3
    assert s.shipWithinDays([7], 1) == 7
    assert s.shipWithinDays([1, 2, 3], 1) == 6  # one day: everything
    assert s.shipWithinDays([5, 5, 5, 5], 4) == 5  # one package per day
    assert s.shipWithinDays([10, 1, 1, 1], 2) == 10
    big = [500] * 50000
    assert s.shipWithinDays(big, 50000) == 500
    assert s.shipWithinDays(big, 1) == 25_000_000

    def brute(ws, d):
        cap = max(ws)
        while True:
            days, load = 1, 0
            for w in ws:
                if load + w > cap:
                    days, load = days + 1, 0
                load += w
            if days <= d:
                return cap
            cap += 1

    rng = random.Random(7)
    for _ in range(300):
        ws = [rng.randint(1, 30) for _ in range(rng.randint(1, 12))]
        d = rng.randint(1, len(ws))
        assert s.shipWithinDays(ws[:], d) == brute(ws, d)
