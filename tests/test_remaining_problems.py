"""Tests for every tracked Python solution that had no tests before.

Each test loads the solution with ``helpers.load_solution`` (no edits to the
solution files are needed to import them). Randomised tests compare against an
independent reference implementation with a fixed seed so failures reproduce.
"""

import bisect
import random
from collections import Counter

from helpers import (TreeNode, build_list, build_tree, inorder,
                     list_to_values, load_solution, tree_to_list)

# ---------- paths ----------
REMOVE_ELEMENTS = "203-remove-linked-list-elements/remove-linked-list-elements.py"
REVERSE_LIST = "206-reverse-linked-list/reverse-linked-list.py"
CAN_FINISH = "207-course-schedule/course-schedule.py"
FIND_ORDER = "210-course-schedule-ii/course-schedule-ii.py"
CONSTRUCT_2D = "2132-convert-1d-array-into-2d-array/convert-1d-array-into-2d-array.py"
CONTAINS_DUP = "217-contains-duplicate/contains-duplicate.py"
INVERT_TREE = "226-invert-binary-tree/invert-binary-tree.py"
KTH_BST = "230-kth-smallest-element-in-a-bst/kth-smallest-element-in-a-bst.py"
PALINDROME_LIST = "234-palindrome-linked-list/palindrome-linked-list.py"
LCA_BST = "235-lowest-common-ancestor-of-a-binary-search-tree/lowest-common-ancestor-of-a-binary-search-tree.py"
SWAP_PAIRS = "24-swap-nodes-in-pairs/swap-nodes-in-pairs.py"
MISSING = "268-missing-number/missing-number.py"
MOVE_ZEROES = "283-move-zeroes/move-zeroes.py"
LIS = "300-longest-increasing-subsequence/longest-increasing-subsequence.py"
NUM_ARRAY = "303-range-sum-query-immutable/range-sum-query-immutable.py"
COIN_CHANGE = "322-coin-change/coin-change.py"
ODD_EVEN = "328-odd-even-linked-list/odd-even-linked-list.py"
COMBO_IV = "377-combination-sum-iv/combination-sum-iv.py"
KTH_MATRIX = "378-kth-smallest-element-in-a-sorted-matrix/kth-smallest-element-in-a-sorted-matrix.py"
FIND_DIFF = "389-find-the-difference/find-the-difference.py"
PACIFIC = "417-pacific-atlantic-water-flow/pacific-atlantic-water-flow.py"
NON_OVERLAP = "435-non-overlapping-intervals/non-overlapping-intervals.py"
FIND_DUPES = "442-find-all-duplicates-in-an-array/find-all-duplicates-in-an-array.py"
FIND_DISAPPEARED = "448-find-all-numbers-disappeared-in-an-array/find-all-numbers-disappeared-in-an-array.py"
ARROWS = "452-minimum-number-of-arrows-to-burst-balloons/minimum-number-of-arrows-to-burst-balloons.py"
MERGE_INTERVALS = "56-merge-intervals/merge-intervals.py"
INSERT_INTERVAL = "57-insert-interval/insert-interval.py"
SUBTREE = "572-subtree-of-another-tree/subtree-of-another-tree.py"
ROTATE_LIST = "61-rotate-list/rotate-list.py"
AVG_LEVELS = "637-average-of-levels-in-binary-tree/average-of-levels-in-binary-tree.py"
CLIMB = "70-climbing-stairs/climbing-stairs.py"
ATOI = "8-string-to-integer-atoi/string-to-integer-atoi.py"
DEDUP_LIST = "83-remove-duplicates-from-sorted-list/remove-duplicates-from-sorted-list.py"
PEAK = "882-peak-index-in-a-mountain-array/peak-index-in-a-mountain-array.py"
MIDDLE_LIST = "908-middle-of-the-linked-list/middle-of-the-linked-list.py"
REVERSE_BETWEEN = "92-reverse-linked-list-ii/reverse-linked-list-ii.py"
VALID_BST = "98-validate-binary-search-tree/validate-binary-search-tree.py"


def _nodes(root):
    """All nodes of a tree, iteratively (safe for deep trees)."""
    out, stack = [], ([root] if root is not None else [])
    while stack:
        node = stack.pop()
        out.append(node)
        for child in (node.left, node.right):
            if child is not None:
                stack.append(child)
    return out


def _find(root, val):
    return next(n for n in _nodes(root) if n.val == val)


def _serialize(root):
    """Structural form of a tree: nested tuples, None for empty."""
    if root is None:
        return None
    return (root.val, _serialize(root.left), _serialize(root.right))


# ---------- 203. Remove Linked List Elements ----------

def test_remove_elements_examples():
    s = load_solution(REMOVE_ELEMENTS)
    assert list_to_values(s.removeElements(build_list([1, 2, 6, 3, 4, 5, 6]), 6)) == [1, 2, 3, 4, 5]
    assert list_to_values(s.removeElements(build_list([7, 7, 7]), 7)) == []
    assert list_to_values(s.removeElements(build_list([1, 2, 2, 1]), 2)) == [1, 1]
    assert s.removeElements(None, 1) is None


def test_remove_elements_random_against_list_filter():
    s = load_solution(REMOVE_ELEMENTS)
    rng = random.Random(20)
    for _ in range(300):
        values = [rng.randint(0, 4) for _ in range(rng.randint(0, 15))]
        val = rng.randint(0, 4)
        got = list_to_values(s.removeElements(build_list(values), val))
        assert got == [v for v in values if v != val]


# ---------- 206. Reverse Linked List ----------

def test_reverse_list_examples():
    s = load_solution(REVERSE_LIST)
    assert list_to_values(s.reverseList(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert list_to_values(s.reverseList(build_list([1, 2]))) == [2, 1]
    assert list_to_values(s.reverseList(build_list([1]))) == [1]
    assert s.reverseList(None) is None


def test_reverse_list_random():
    s = load_solution(REVERSE_LIST)
    rng = random.Random(21)
    for _ in range(200):
        values = [rng.randint(-9, 9) for _ in range(rng.randint(0, 20))]
        assert list_to_values(s.reverseList(build_list(values))) == values[::-1]


# ---------- 207. Course Schedule ----------

def _has_cycle(n, prereqs):
    graph = [[] for _ in range(n)]
    for a, b in prereqs:
        graph[b].append(a)
    state = [0] * n  # 0 new, 1 on stack, 2 done

    def dfs(u):
        state[u] = 1
        for v in graph[u]:
            if state[v] == 1 or (state[v] == 0 and dfs(v)):
                return True
        state[u] = 2
        return False

    return any(state[u] == 0 and dfs(u) for u in range(n))


def test_can_finish_examples():
    s = load_solution(CAN_FINISH)
    assert s.canFinish(2, [[1, 0]]) is True
    assert s.canFinish(2, [[1, 0], [0, 1]]) is False
    assert s.canFinish(1, []) is True
    assert s.canFinish(3, [[0, 1], [1, 2], [2, 0]]) is False


def test_can_finish_random_against_dfs_cycle_check():
    s = load_solution(CAN_FINISH)
    rng = random.Random(22)
    for _ in range(300):
        n = rng.randint(1, 8)
        prereqs = [[a, b] for a in range(n) for b in range(n)
                   if a != b and rng.random() < 0.15]
        assert s.canFinish(n, prereqs) is (not _has_cycle(n, prereqs))


# ---------- 210. Course Schedule II ----------

def _valid_order(order, n, prereqs):
    if sorted(order) != list(range(n)):
        return False
    pos = {c: i for i, c in enumerate(order)}
    return all(pos[b] < pos[a] for a, b in prereqs)


def test_find_order_examples():
    s = load_solution(FIND_ORDER)
    assert s.findOrder(2, [[1, 0]]) == [0, 1]
    assert s.findOrder(2, [[1, 0], [0, 1]]) == []
    assert s.findOrder(1, []) == [0]
    prereqs = [[1, 0], [2, 0], [3, 1], [3, 2]]
    assert _valid_order(s.findOrder(4, prereqs), 4, prereqs)


def test_find_order_random_is_valid_or_empty_on_cycle():
    s = load_solution(FIND_ORDER)
    rng = random.Random(23)
    for _ in range(300):
        n = rng.randint(1, 8)
        prereqs = [[a, b] for a in range(n) for b in range(n)
                   if a != b and rng.random() < 0.2]
        order = s.findOrder(n, prereqs)
        if _has_cycle(n, prereqs):
            assert order == []
        else:
            assert _valid_order(order, n, prereqs)


# ---------- 2132. Convert 1D Array Into 2D Array ----------

def test_construct_2d_examples():
    s = load_solution(CONSTRUCT_2D)
    assert s.construct2DArray([1, 2, 3, 4], 2, 2) == [[1, 2], [3, 4]]
    assert s.construct2DArray([1, 2, 3], 1, 3) == [[1, 2, 3]]
    assert s.construct2DArray([1, 2, 3], 2, 2) == []
    assert s.construct2DArray([1], 1, 2) == []


# ---------- 217. Contains Duplicate ----------

def test_contains_duplicate_examples():
    s = load_solution(CONTAINS_DUP)
    assert s.containsDuplicate([1, 2, 3, 1]) is True
    assert s.containsDuplicate([1, 2, 3, 4]) is False
    assert s.containsDuplicate([1]) is False
    assert s.containsDuplicate([0, 0]) is True


def test_contains_duplicate_random():
    s = load_solution(CONTAINS_DUP)
    rng = random.Random(24)
    for _ in range(300):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(0, 25))]
        assert s.containsDuplicate(nums) is (len(set(nums)) != len(nums))


# ---------- 226. Invert Binary Tree ----------

def test_invert_tree_examples():
    s = load_solution(INVERT_TREE)
    assert tree_to_list(s.invertTree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert tree_to_list(s.invertTree(build_tree([2, 1, 3]))) == [2, 3, 1]
    assert s.invertTree(None) is None


def test_invert_tree_twice_is_identity():
    s = load_solution(INVERT_TREE)
    values = [1, 2, 3, None, 4, 5, None, 6, None, None, 7]
    root = build_tree(values)
    assert tree_to_list(s.invertTree(s.invertTree(root))) == values


# ---------- 230. Kth Smallest Element in a BST ----------

def _balanced_bst(sorted_vals, lo=0, hi=None):
    if hi is None:
        hi = len(sorted_vals)
    if lo >= hi:
        return None
    mid = (lo + hi) // 2
    return TreeNode(sorted_vals[mid], _balanced_bst(sorted_vals, lo, mid),
                    _balanced_bst(sorted_vals, mid + 1, hi))


def test_kth_smallest_bst_examples():
    s = load_solution(KTH_BST)
    assert s.kthSmallest(build_tree([3, 1, 4, None, 2]), 1) == 1
    assert s.kthSmallest(build_tree([5, 3, 6, 2, 4, None, None, 1]), 3) == 3
    assert s.kthSmallest(build_tree([1]), 1) == 1


def test_kth_smallest_bst_random():
    s = load_solution(KTH_BST)
    rng = random.Random(25)
    for _ in range(200):
        vals = sorted(rng.sample(range(-100, 100), rng.randint(1, 30)))
        root = _balanced_bst(vals)
        k = rng.randint(1, len(vals))
        assert s.kthSmallest(root, k) == vals[k - 1]


# ---------- 234. Palindrome Linked List ----------

def test_palindrome_list_examples():
    s = load_solution(PALINDROME_LIST)
    assert s.isPalindrome(build_list([1, 2, 2, 1])) is True
    assert s.isPalindrome(build_list([1, 2, 3, 2, 1])) is True
    assert s.isPalindrome(build_list([1, 2])) is False
    assert s.isPalindrome(build_list([1])) is True
    assert s.isPalindrome(None) is True


def test_palindrome_list_random_and_input_preserved():
    s = load_solution(PALINDROME_LIST)
    rng = random.Random(26)
    for _ in range(300):
        values = [rng.randint(0, 2) for _ in range(rng.randint(0, 8))]
        head = build_list(values)
        assert s.isPalindrome(head) is (values == values[::-1])
        # The check must not leave the caller's list reversed or altered.
        assert list_to_values(head) == values


# ---------- 235. Lowest Common Ancestor of a BST ----------

LCA_VALUES = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]


def test_lca_bst_examples():
    s = load_solution(LCA_BST)
    root = build_tree(LCA_VALUES)
    assert s.lowestCommonAncestor(root, _find(root, 2), _find(root, 8)).val == 6
    root = build_tree(LCA_VALUES)
    assert s.lowestCommonAncestor(root, _find(root, 2), _find(root, 4)).val == 2
    root = build_tree(LCA_VALUES)
    assert s.lowestCommonAncestor(root, _find(root, 3), _find(root, 5)).val == 4


def test_lca_bst_node_is_its_own_ancestor():
    s = load_solution(LCA_BST)
    root = build_tree(LCA_VALUES)
    assert s.lowestCommonAncestor(root, _find(root, 2), _find(root, 4)) is _find(root, 2)


# ---------- 24. Swap Nodes in Pairs ----------

def test_swap_pairs_examples():
    s = load_solution(SWAP_PAIRS)
    assert list_to_values(s.swapPairs(build_list([1, 2, 3, 4]))) == [2, 1, 4, 3]
    assert list_to_values(s.swapPairs(build_list([1, 2, 3]))) == [2, 1, 3]
    assert list_to_values(s.swapPairs(build_list([1]))) == [1]
    assert s.swapPairs(None) is None


def test_swap_pairs_random():
    s = load_solution(SWAP_PAIRS)
    rng = random.Random(27)
    for _ in range(200):
        values = list(range(rng.randint(0, 15)))
        expected = values[:]
        for i in range(0, len(expected) - 1, 2):
            expected[i], expected[i + 1] = expected[i + 1], expected[i]
        assert list_to_values(s.swapPairs(build_list(values))) == expected


# ---------- 268. Missing Number ----------

def test_missing_number_examples():
    s = load_solution(MISSING)
    assert s.missingNumber([3, 0, 1]) == 2
    assert s.missingNumber([0, 1]) == 2
    assert s.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert s.missingNumber([0]) == 1


def test_missing_number_random():
    s = load_solution(MISSING)
    rng = random.Random(28)
    for _ in range(300):
        n = rng.randint(1, 30)
        missing = rng.randint(0, n)
        nums = [v for v in range(n + 1) if v != missing]
        rng.shuffle(nums)
        assert s.missingNumber(nums) == missing


# ---------- 283. Move Zeroes ----------

def test_move_zeroes_examples():
    s = load_solution(MOVE_ZEROES)
    nums = [0, 1, 0, 3, 12]
    s.moveZeroes(nums)
    assert nums == [1, 3, 12, 0, 0]
    nums = [0]
    s.moveZeroes(nums)
    assert nums == [0]


def test_move_zeroes_random_keeps_order_of_nonzeros():
    s = load_solution(MOVE_ZEROES)
    rng = random.Random(29)
    for _ in range(300):
        nums = [rng.randint(0, 3) for _ in range(rng.randint(1, 15))]
        expected = [v for v in nums if v != 0] + [0] * nums.count(0)
        s.moveZeroes(nums)
        assert nums == expected


# ---------- 300. Longest Increasing Subsequence ----------

def test_lis_examples():
    s = load_solution(LIS)
    assert s.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert s.lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4
    assert s.lengthOfLIS([7, 7, 7]) == 1
    assert s.lengthOfLIS([1]) == 1
    assert s.lengthOfLIS([]) == 0


def test_lis_random_against_patience_sorting():
    s = load_solution(LIS)
    rng = random.Random(30)
    for _ in range(300):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(0, 30))]
        tails = []
        for v in nums:
            i = bisect.bisect_left(tails, v)
            if i == len(tails):
                tails.append(v)
            else:
                tails[i] = v
        assert s.lengthOfLIS(nums) == len(tails)


# ---------- 303. Range Sum Query - Immutable ----------

def test_num_array_examples():
    s = load_solution(NUM_ARRAY, [-2, 0, 3, -5, 2, -1], class_name="NumArray")
    assert s.sumRange(0, 2) == 1
    assert s.sumRange(2, 5) == -1
    assert s.sumRange(0, 5) == -3
    assert s.sumRange(4, 4) == 2


def test_num_array_random():
    nums_rng = random.Random(31)
    for _ in range(50):
        nums = [nums_rng.randint(-50, 50) for _ in range(nums_rng.randint(1, 30))]
        s = load_solution(NUM_ARRAY, nums, class_name="NumArray")
        for _ in range(20):
            i = nums_rng.randint(0, len(nums) - 1)
            j = nums_rng.randint(i, len(nums) - 1)
            assert s.sumRange(i, j) == sum(nums[i:j + 1])


# ---------- 322. Coin Change ----------

def test_coin_change_examples():
    s = load_solution(COIN_CHANGE)
    assert s.coinChange([1, 2, 5], 11) == 3
    assert s.coinChange([2], 3) == -1
    assert s.coinChange([1], 0) == 0
    assert s.coinChange([1], 2) == 2
    assert s.coinChange([2, 5, 10, 1], 27) == 4


def test_coin_change_unreachable_amount():
    s = load_solution(COIN_CHANGE)
    assert s.coinChange([3, 5], 7) == -1


def test_coin_change_large_amount_does_not_overflow_stack():
    s = load_solution(COIN_CHANGE)
    assert s.coinChange([1, 2], 5000) == 2500


def test_coin_change_random_against_bottom_up_dp():
    s = load_solution(COIN_CHANGE)
    rng = random.Random(32)
    for _ in range(300):
        coins = list({rng.randint(1, 12) for _ in range(rng.randint(1, 4))})
        amount = rng.randint(0, 60)
        best = [0] + [float("inf")] * amount
        for a in range(1, amount + 1):
            for c in coins:
                if c <= a:
                    best[a] = min(best[a], best[a - c] + 1)
        expected = -1 if best[amount] == float("inf") else best[amount]
        assert s.coinChange(coins, amount) == expected


# ---------- 328. Odd Even Linked List ----------

def test_odd_even_examples():
    s = load_solution(ODD_EVEN)
    assert list_to_values(s.oddEvenList(build_list([1, 2, 3, 4, 5]))) == [1, 3, 5, 2, 4]
    assert list_to_values(s.oddEvenList(build_list([2, 1, 3, 5, 6, 4, 7]))) == [2, 3, 6, 7, 1, 5, 4]
    assert list_to_values(s.oddEvenList(build_list([1, 2]))) == [1, 2]
    assert s.oddEvenList(None) is None


def test_odd_even_random():
    s = load_solution(ODD_EVEN)
    rng = random.Random(33)
    for _ in range(300):
        values = [rng.randint(0, 9) for _ in range(rng.randint(0, 15))]
        expected = values[0::2] + values[1::2]
        assert list_to_values(s.oddEvenList(build_list(values))) == expected


# ---------- 377. Combination Sum IV ----------

def test_combination_sum_iv_examples():
    s = load_solution(COMBO_IV)
    assert s.combinationSum4([1, 2, 3], 4) == 7
    assert s.combinationSum4([9], 3) == 0
    assert s.combinationSum4([1, 2], 3) == 3


def test_combination_sum_iv_random_against_dp():
    s = load_solution(COMBO_IV)
    rng = random.Random(34)
    for _ in range(300):
        nums = list({rng.randint(1, 6) for _ in range(rng.randint(1, 4))})
        target = rng.randint(1, 20)
        ways = [1] + [0] * target
        for t in range(1, target + 1):
            ways[t] = sum(ways[t - n] for n in nums if n <= t)
        assert s.combinationSum4(nums, target) == ways[target]


# ---------- 378. Kth Smallest Element in a Sorted Matrix ----------

def test_kth_matrix_examples():
    s = load_solution(KTH_MATRIX)
    matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    assert s.kthSmallest(matrix, 8) == 13
    assert s.kthSmallest([[-5]], 1) == -5


def test_kth_matrix_random_against_flatten_sort():
    s = load_solution(KTH_MATRIX)
    rng = random.Random(35)
    for _ in range(200):
        n = rng.randint(1, 6)
        # x[i] + y[j] with sorted x and y gives a matrix sorted along rows AND columns,
        # which is what the problem guarantees.
        x = sorted(rng.randint(-10, 10) for _ in range(n))
        y = sorted(rng.randint(-10, 10) for _ in range(n))
        rows = [[x[i] + y[j] for j in range(n)] for i in range(n)]
        flat = sorted(v for row in rows for v in row)
        k = rng.randint(1, n * n)
        assert s.kthSmallest(rows, k) == flat[k - 1]


# ---------- 389. Find the Difference ----------

def test_find_difference_examples():
    s = load_solution(FIND_DIFF)
    assert s.findTheDifference("abcd", "abcde") == "e"
    assert s.findTheDifference("a", "aa") == "a"
    assert s.findTheDifference("", "y") == "y"


def test_find_difference_random():
    s = load_solution(FIND_DIFF)
    rng = random.Random(36)
    for _ in range(300):
        base = [rng.choice("abcxyz") for _ in range(rng.randint(0, 12))]
        extra = rng.choice("abcxyz")
        shuffled = base + [extra]
        rng.shuffle(shuffled)
        assert s.findTheDifference("".join(base), "".join(shuffled)) == extra


# ---------- 417. Pacific Atlantic Water Flow ----------

PACIFIC_GRID = [
    [1, 2, 2, 3, 5],
    [3, 2, 3, 4, 4],
    [2, 4, 5, 3, 1],
    [6, 7, 1, 4, 5],
    [5, 1, 1, 2, 4],
]


def test_pacific_atlantic_example():
    s = load_solution(PACIFIC)
    got = sorted(s.pacificAtlantic(PACIFIC_GRID))
    assert got == [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]


def test_pacific_atlantic_single_cell():
    s = load_solution(PACIFIC)
    assert s.pacificAtlantic([[1]]) == [[0, 0]]


def test_pacific_atlantic_random_against_reverse_search():
    s = load_solution(PACIFIC)
    rng = random.Random(37)

    def reference(h):
        m, n = len(h), len(h[0])

        def reach(starts):
            seen, stack = set(starts), list(starts)
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen \
                            and h[nr][nc] >= h[r][c]:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            return seen

        pac = [(0, c) for c in range(n)] + [(r, 0) for r in range(m)]
        atl = [(m - 1, c) for c in range(n)] + [(r, n - 1) for r in range(m)]
        return sorted([r, c] for r, c in reach(pac) & reach(atl))

    for _ in range(200):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        h = [[rng.randint(0, 5) for _ in range(n)] for _ in range(m)]
        assert sorted(s.pacificAtlantic(h)) == reference(h)


# ---------- 435. Non-overlapping Intervals ----------

def test_non_overlapping_examples():
    s = load_solution(NON_OVERLAP)
    assert s.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert s.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert s.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0
    assert s.eraseOverlapIntervals([]) == 0


def test_non_overlapping_random_against_bruteforce():
    s = load_solution(NON_OVERLAP)
    rng = random.Random(38)

    def best_kept(intervals):
        # Brute force over subsets: keep the largest pairwise non-overlapping set.
        n, best = len(intervals), 0
        for mask in range(1 << n):
            chosen = [intervals[i] for i in range(n) if mask >> i & 1]
            ok = all(a[1] <= b[0] or b[1] <= a[0]
                     for i, a in enumerate(chosen) for b in chosen[i + 1:])
            if ok:
                best = max(best, len(chosen))
        return n - best

    for _ in range(200):
        intervals = []
        for _ in range(rng.randint(0, 7)):
            a = rng.randint(0, 10)
            intervals.append([a, a + rng.randint(1, 4)])
        assert s.eraseOverlapIntervals([x[:] for x in intervals]) == best_kept(intervals)


# ---------- 442. Find All Duplicates in an Array ----------

def test_find_duplicates_examples():
    s = load_solution(FIND_DUPES)
    assert sorted(s.findDuplicates([4, 3, 2, 7, 8, 2, 3, 1])) == [2, 3]
    assert s.findDuplicates([1, 1, 2]) == [1]
    assert s.findDuplicates([1]) == []


def test_find_duplicates_random_and_input_restored():
    s = load_solution(FIND_DUPES)
    rng = random.Random(39)
    for _ in range(300):
        n = rng.randint(1, 20)
        # LeetCode constraint: each value appears at most twice. Resample until it holds.
        while True:
            nums = [rng.randint(1, n) for _ in range(n)]
            if max(Counter(nums).values()) <= 2:
                break
        original = nums[:]
        expected = sorted(v for v, c in Counter(nums).items() if c == 2)
        assert sorted(s.findDuplicates(nums)) == expected
        assert nums == original


# ---------- 448. Find All Numbers Disappeared in an Array ----------

def test_find_disappeared_examples():
    s = load_solution(FIND_DISAPPEARED)
    assert sorted(s.findDisappearedNumbers([4, 3, 2, 7, 8, 2, 3, 1])) == [5, 6]
    assert sorted(s.findDisappearedNumbers([1, 1])) == [2]
    assert sorted(s.findDisappearedNumbers([1])) == []


def test_find_disappeared_random_against_set_difference():
    s = load_solution(FIND_DISAPPEARED)
    rng = random.Random(40)
    for _ in range(300):
        n = rng.randint(1, 20)
        nums = [rng.randint(1, n) for _ in range(n)]
        expected = sorted(set(range(1, n + 1)) - set(nums))
        assert sorted(s.findDisappearedNumbers(nums)) == expected


# ---------- 452. Minimum Number of Arrows to Burst Balloons ----------

def test_arrows_examples():
    s = load_solution(ARROWS)
    assert s.findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert s.findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert s.findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    assert s.findMinArrowShots([[1, 2]]) == 1
    assert s.findMinArrowShots([]) == 0


def test_arrows_random_against_greedy_reference():
    s = load_solution(ARROWS)
    rng = random.Random(41)
    for _ in range(300):
        points = []
        for _ in range(rng.randint(1, 12)):
            a = rng.randint(-10, 10)
            points.append([a, a + rng.randint(0, 6)])
        ref, end = 0, None
        for lo, hi in sorted(points, key=lambda p: p[1]):
            if end is None or lo > end:
                ref += 1
                end = hi
        assert s.findMinArrowShots([p[:] for p in points]) == ref


# ---------- 56. Merge Intervals ----------

def test_merge_intervals_examples():
    s = load_solution(MERGE_INTERVALS)
    assert s.merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert s.merge([[1, 4], [4, 5]]) == [[1, 5]]
    assert s.merge([[1, 4], [0, 4]]) == [[0, 4]]
    assert s.merge([[1, 4]]) == [[1, 4]]


def test_merge_intervals_unsorted_input():
    s = load_solution(MERGE_INTERVALS)
    assert s.merge([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]
    assert s.merge([[1, 4], [0, 0]]) == [[0, 0], [1, 4]]


def test_merge_intervals_random_against_reference():
    s = load_solution(MERGE_INTERVALS)
    rng = random.Random(42)

    def reference(intervals):
        out = []
        for lo, hi in sorted(intervals):
            if out and lo <= out[-1][1]:
                out[-1][1] = max(out[-1][1], hi)
            else:
                out.append([lo, hi])
        return out

    for _ in range(300):
        intervals = []
        for _ in range(rng.randint(1, 10)):
            a = rng.randint(0, 30)
            intervals.append([a, a + rng.randint(0, 6)])
        assert s.merge([x[:] for x in intervals]) == reference(intervals)


# ---------- 57. Insert Interval ----------

def test_insert_interval_examples():
    s = load_solution(INSERT_INTERVAL)
    assert s.insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert s.insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    assert s.insert([], [5, 7]) == [[5, 7]]
    assert s.insert([[1, 5]], [6, 8]) == [[1, 5], [6, 8]]
    assert s.insert([[1, 5]], [5, 7]) == [[1, 7]]
    assert s.insert([[3, 5]], [1, 2]) == [[1, 2], [3, 5]]


def test_insert_interval_random_against_reference():
    s = load_solution(INSERT_INTERVAL)
    rng = random.Random(43)

    def reference(intervals, new):
        out = []
        for lo, hi in sorted(intervals + [new]):
            if out and lo <= out[-1][1]:
                out[-1][1] = max(out[-1][1], hi)
            else:
                out.append([lo, hi])
        return out

    for _ in range(300):
        base = []
        x = 0
        for _ in range(rng.randint(0, 6)):
            x += rng.randint(2, 5)
            length = rng.randint(0, 3)
            base.append([x, x + length])
            x += length
        a = rng.randint(0, 30)
        new = [a, a + rng.randint(0, 5)]
        assert s.insert([b[:] for b in base], new[:]) == reference(base, new)


# ---------- 572. Subtree of Another Tree ----------

def test_subtree_examples():
    s = load_solution(SUBTREE)
    assert s.isSubtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])) is True
    assert s.isSubtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]),
                       build_tree([4, 1, 2])) is False
    assert s.isSubtree(build_tree([1]), build_tree([1])) is True
    assert s.isSubtree(build_tree([1, 2]), build_tree([2, 3])) is False


def test_subtree_random_against_bruteforce():
    s = load_solution(SUBTREE)
    rng = random.Random(44)
    for _ in range(300):
        root_vals = [rng.randint(0, 2) for _ in range(rng.randint(1, 9))]
        sub_vals = [rng.randint(0, 2) for _ in range(rng.randint(1, 4))]
        root, sub = build_tree(root_vals), build_tree(sub_vals)
        expected = any(_serialize(n) == _serialize(sub) for n in _nodes(root))
        assert s.isSubtree(root, sub) is expected


# ---------- 61. Rotate List ----------

def test_rotate_list_examples():
    s = load_solution(ROTATE_LIST)
    assert list_to_values(s.rotateRight(build_list([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3]
    assert list_to_values(s.rotateRight(build_list([0, 1, 2]), 4)) == [2, 0, 1]
    assert list_to_values(s.rotateRight(build_list([1]), 5)) == [1]
    assert s.rotateRight(None, 3) is None


def test_rotate_list_random():
    s = load_solution(ROTATE_LIST)
    rng = random.Random(45)
    for _ in range(300):
        values = [rng.randint(0, 9) for _ in range(rng.randint(1, 12))]
        k = rng.randint(0, 25)
        n = len(values)
        k %= n
        expected = values[n - k:] + values[:n - k] if k else values[:]
        assert list_to_values(s.rotateRight(build_list(values), k)) == expected


# ---------- 637. Average of Levels in Binary Tree ----------

def test_average_levels_examples():
    s = load_solution(AVG_LEVELS)
    assert s.averageOfLevels(build_tree([3, 9, 20, None, None, 15, 7])) == [3.0, 14.5, 11.0]
    assert s.averageOfLevels(build_tree([3])) == [3.0]
    assert s.averageOfLevels(build_tree([])) == []


def test_average_levels_random_against_reference():
    s = load_solution(AVG_LEVELS)
    rng = random.Random(46)

    def reference(root):
        levels, frontier = [], [root] if root else []
        while frontier:
            levels.append(sum(n.val for n in frontier) / len(frontier))
            frontier = [c for n in frontier for c in (n.left, n.right) if c is not None]
        return levels

    for _ in range(300):
        n = rng.randint(1, 15)
        root = TreeNode(rng.randint(-9, 9))
        slots = [root]
        for _ in range(n - 1):
            parent = rng.choice(slots)
            child = TreeNode(rng.randint(-9, 9))
            if parent.left is None and (parent.right is not None or rng.random() < 0.5):
                parent.left = child
            else:
                parent.right = child
            slots.append(child)
        got = s.averageOfLevels(root)
        expected = reference(root)
        assert len(got) == len(expected)
        for g, e in zip(got, expected):
            assert abs(g - e) < 1e-9


# ---------- 70. Climbing Stairs ----------

def test_climb_examples():
    s = load_solution(CLIMB)
    assert s.climbStairs(1) == 1
    assert s.climbStairs(2) == 2
    assert s.climbStairs(3) == 3
    assert s.climbStairs(5) == 8
    assert s.climbStairs(10) == 89


def test_climb_random_against_iterative_fibonacci():
    s = load_solution(CLIMB)
    # ways(1) = 1, ways(2) = 2, ways(n) = ways(n-1) + ways(n-2)
    prev, cur = 1, 2
    for n in range(2, 46):
        assert s.climbStairs(n) == cur
        prev, cur = cur, prev + cur
    assert s.climbStairs(1) == 1


# ---------- 8. String to Integer (atoi) ----------

def test_atoi_examples():
    s = load_solution(ATOI)
    assert s.myAtoi("42") == 42
    assert s.myAtoi("   -42") == -42
    assert s.myAtoi("4193 with words") == 4193
    assert s.myAtoi("+1") == 1


def test_atoi_rejects_invalid_prefixes():
    s = load_solution(ATOI)
    assert s.myAtoi("words and 987") == 0
    assert s.myAtoi("words 1") == 0
    assert s.myAtoi("+-12") == 0
    assert s.myAtoi("  -  5") == 0
    assert s.myAtoi("") == 0
    assert s.myAtoi("0-1") == 0


def test_atoi_clamps_to_32_bit_range():
    s = load_solution(ATOI)
    assert s.myAtoi("-91283472332") == -2147483648
    assert s.myAtoi("-2147483649") == -2147483648
    assert s.myAtoi("2147483648") == 2147483647
    assert s.myAtoi("2147483647") == 2147483647


def test_atoi_ignores_non_ascii_digit_lookalikes():
    s = load_solution(ATOI)
    # '²' passes str.isdigit() but int('²') raises ValueError; it must end parsing.
    assert s.myAtoi("2²") == 2


# ---------- 83. Remove Duplicates from Sorted List ----------

def test_dedup_list_examples():
    s = load_solution(DEDUP_LIST)
    assert list_to_values(s.deleteDuplicates(build_list([1, 1, 2]))) == [1, 2]
    assert list_to_values(s.deleteDuplicates(build_list([1, 1, 2, 3, 3]))) == [1, 2, 3]
    assert list_to_values(s.deleteDuplicates(build_list([1, 1, 1]))) == [1]
    assert s.deleteDuplicates(None) is None


def test_dedup_list_random():
    s = load_solution(DEDUP_LIST)
    rng = random.Random(47)
    for _ in range(300):
        values = sorted(rng.randint(0, 5) for _ in range(rng.randint(0, 15)))
        expected = sorted(set(values))
        assert list_to_values(s.deleteDuplicates(build_list(values))) == expected


# ---------- 882. Peak Index in a Mountain Array ----------

def test_peak_examples():
    s = load_solution(PEAK)
    assert s.peakIndexInMountainArray([0, 1, 0]) == 1
    assert s.peakIndexInMountainArray([0, 2, 1, 0]) == 1
    assert s.peakIndexInMountainArray([0, 10, 5, 2]) == 1
    assert s.peakIndexInMountainArray([3, 4, 5, 1]) == 2


def test_peak_random_mountains():
    s = load_solution(PEAK)
    rng = random.Random(48)
    for _ in range(300):
        peak = rng.randint(1, 30)          # index of the peak
        tail = rng.randint(1, 30)          # elements after the peak
        # Strictly increasing up to the peak, strictly decreasing after it.
        up = [i * 2 for i in range(peak + 1)]           # indices 0..peak, peak value up[-1]
        down = [up[-1] - (i + 1) for i in range(tail)]  # stays below the peak value
        arr = up + down
        assert s.peakIndexInMountainArray(arr) == peak


# ---------- 908. Middle of the Linked List ----------

def test_middle_list_examples():
    s = load_solution(MIDDLE_LIST)
    assert list_to_values(s.middleNode(build_list([1, 2, 3, 4, 5]))) == [3, 4, 5]
    assert list_to_values(s.middleNode(build_list([1, 2, 3, 4, 5, 6]))) == [4, 5, 6]
    assert list_to_values(s.middleNode(build_list([1]))) == [1]


def test_middle_list_random():
    s = load_solution(MIDDLE_LIST)
    rng = random.Random(49)
    for _ in range(300):
        values = [rng.randint(0, 9) for _ in range(rng.randint(1, 20))]
        assert list_to_values(s.middleNode(build_list(values))) == values[len(values) // 2:]


# ---------- 92. Reverse Linked List II ----------

def test_reverse_between_examples():
    s = load_solution(REVERSE_BETWEEN)
    assert list_to_values(s.reverseBetween(build_list([1, 2, 3, 4, 5]), 2, 4)) == [1, 4, 3, 2, 5]
    assert list_to_values(s.reverseBetween(build_list([5]), 1, 1)) == [5]
    assert list_to_values(s.reverseBetween(build_list([1, 2, 3]), 1, 3)) == [3, 2, 1]
    assert list_to_values(s.reverseBetween(build_list([1, 2, 3, 4, 5]), 1, 5)) == [5, 4, 3, 2, 1]


def test_reverse_between_random():
    s = load_solution(REVERSE_BETWEEN)
    rng = random.Random(50)
    for _ in range(300):
        n = rng.randint(1, 15)
        values = list(range(n))
        left = rng.randint(1, n)
        right = rng.randint(left, n)
        expected = values[:left - 1] + values[left - 1:right][::-1] + values[right:]
        assert list_to_values(s.reverseBetween(build_list(values), left, right)) == expected


# ---------- 98. Validate Binary Search Tree ----------

def test_valid_bst_examples():
    s = load_solution(VALID_BST)
    assert s.isValidBST(build_tree([2, 1, 3])) is True
    assert s.isValidBST(build_tree([5, 1, 4, None, None, 3, 6])) is False
    assert s.isValidBST(build_tree([2, None, 3])) is True
    assert s.isValidBST(build_tree([])) is True


def test_valid_bst_rejects_duplicates():
    s = load_solution(VALID_BST)
    assert s.isValidBST(build_tree([2, 2, 2])) is False
    assert s.isValidBST(build_tree([1, 1])) is False


def test_valid_bst_random_against_inorder_check():
    s = load_solution(VALID_BST)
    rng = random.Random(51)
    for _ in range(300):
        n = rng.randint(1, 10)
        vals = [rng.randint(0, 6) for _ in range(n)]
        root = build_tree(vals)
        if root is None:
            continue
        seq = inorder(root)
        expected = all(a < b for a, b in zip(seq, seq[1:]))
        assert s.isValidBST(root) is expected
