"""Tests for batch r83: 955, 956, 957, 958, 959, 960, 961, 962."""
import itertools
import random

from helpers import build_tree, load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py", class_name="Solution")


# ---- 955 ----
def _del2_ref(strs):
    m = len(strs[0])
    for k in range(m + 1):
        for dele in itertools.combinations(range(m), k):
            d = set(dele)
            rows = ["".join(c for i, c in enumerate(s) if i not in d) for s in strs]
            if rows == sorted(rows):
                return k


def test_955_examples():
    s = sol("955-delete-columns-to-make-sorted-ii", "delete-columns-to-make-sorted-ii")
    assert s.minDeletionSize(["ca", "bb", "ac"]) == 1
    assert s.minDeletionSize(["xc", "yb", "za"]) == 0
    assert s.minDeletionSize(["zyx", "wvu", "tsr"]) == 3
    assert s.minDeletionSize(["a"]) == 0


def test_955_random():
    s = sol("955-delete-columns-to-make-sorted-ii", "delete-columns-to-make-sorted-ii")
    rng = random.Random(955)
    for _ in range(300):
        n, m = rng.randint(1, 4), rng.randint(1, 6)
        strs = ["".join(rng.choice("abc") for _ in range(m)) for _ in range(n)]
        assert s.minDeletionSize(strs) == _del2_ref(strs), strs


# ---- 956 ----
def _bb_ref(rods):
    best = 0
    for assign in itertools.product((0, 1, 2), repeat=len(rods)):
        a = sum(r for r, x in zip(rods, assign) if x == 1)
        b = sum(r for r, x in zip(rods, assign) if x == 2)
        if a == b:
            best = max(best, a)
    return best


def test_956_examples():
    s = sol("956-tallest-billboard", "tallest-billboard")
    assert s.tallestBillboard([1, 2, 3, 6]) == 6
    assert s.tallestBillboard([1, 2, 3, 4, 5, 6]) == 10
    assert s.tallestBillboard([1, 2]) == 0


def test_956_random():
    s = sol("956-tallest-billboard", "tallest-billboard")
    rng = random.Random(956)
    for _ in range(100):
        rods = [rng.randint(1, 12) for _ in range(rng.randint(1, 8))]
        assert s.tallestBillboard(rods) == _bb_ref(rods), rods


# ---- 957 ----
def _prison_ref(cells, n):
    cells = list(cells)
    for _ in range(n):
        cells = [1 if 0 < i < 7 and cells[i - 1] == cells[i + 1] else 0 for i in range(8)]
    return cells


def test_957_examples():
    s = sol("957-prison-cells-after-n-days", "prison-cells-after-n-days")
    assert s.prisonAfterNDays([0, 1, 0, 1, 1, 0, 0, 1], 7) == [0, 0, 1, 1, 0, 0, 0, 0]
    assert s.prisonAfterNDays([1, 0, 0, 1, 0, 0, 1, 0], 1000000000) == [0, 0, 1, 1, 1, 1, 1, 0]


def test_957_random():
    s = sol("957-prison-cells-after-n-days", "prison-cells-after-n-days")
    rng = random.Random(957)
    for _ in range(300):
        cells = [rng.randint(0, 1) for _ in range(8)]
        n = rng.randint(1, 100)
        assert s.prisonAfterNDays(cells, n) == _prison_ref(cells, n), (cells, n)


# ---- 958 ----
def _complete_ref(vals):
    # vals: heap-ordered list with None holes; complete iff no None before a real node
    # (only valid for array form built level-by-level without gaps below None).
    seen_none = False
    for v in vals:
        if v is None:
            seen_none = True
        elif seen_none:
            return False
    return True


def test_958_examples():
    s = sol("958-check-completeness-of-a-binary-tree", "check-completeness-of-a-binary-tree")
    assert s.isCompleteTree(build_tree([1, 2, 3, 4, 5, 6])) is True
    assert s.isCompleteTree(build_tree([1, 2, 3, 4, 5, None, 7])) is False
    assert s.isCompleteTree(build_tree([1])) is True
    assert s.isCompleteTree(build_tree([1, None, 2])) is False


def test_958_random():
    s = sol("958-check-completeness-of-a-binary-tree", "check-completeness-of-a-binary-tree")
    rng = random.Random(958)
    for _ in range(200):
        # heap-indexed presence pattern; build node objects directly.
        size = rng.randint(1, 15)
        present = [True] + [False] * (size - 1)
        for i in range(1, size):
            present[i] = present[(i - 1) // 2] and rng.random() < 0.8
        # trim to presence
        idx = [i for i in range(size) if present[i]]
        ref = idx == list(range(len(idx)))
        nodes = {}
        TreeNode = type(build_tree([0]))
        for i in idx:
            nodes[i] = TreeNode(i)
        for i in idx:
            if 2 * i + 1 in nodes:
                nodes[i].left = nodes[2 * i + 1]
            if 2 * i + 2 in nodes:
                nodes[i].right = nodes[2 * i + 2]
        assert s.isCompleteTree(nodes[0]) == ref, present


# ---- 959 ----
def _regions_ref(grid):
    n = len(grid)
    sz = 3 * n
    g = [[0] * sz for _ in range(sz)]
    for r in range(n):
        for c in range(n):
            if grid[r][c] == "/":
                for k in range(3):
                    g[3 * r + k][3 * c + 2 - k] = 1
            elif grid[r][c] == "\\":
                for k in range(3):
                    g[3 * r + k][3 * c + k] = 1
    cnt = 0
    for i in range(sz):
        for j in range(sz):
            if g[i][j] == 0:
                cnt += 1
                st = [(i, j)]
                g[i][j] = 1
                while st:
                    x, y = st.pop()
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a, b = x + dx, y + dy
                        if 0 <= a < sz and 0 <= b < sz and g[a][b] == 0:
                            g[a][b] = 1
                            st.append((a, b))
    return cnt


def test_959_examples():
    s = sol("959-regions-cut-by-slashes", "regions-cut-by-slashes")
    assert s.regionsBySlashes([" /", "/ "]) == 2
    assert s.regionsBySlashes([" /", "  "]) == 1
    assert s.regionsBySlashes(["/\\", "\\/"]) == 5


def test_959_random():
    s = sol("959-regions-cut-by-slashes", "regions-cut-by-slashes")
    rng = random.Random(959)
    for _ in range(200):
        n = rng.randint(1, 6)
        grid = ["".join(rng.choice(" /\\") for _ in range(n)) for _ in range(n)]
        assert s.regionsBySlashes(grid) == _regions_ref(grid), grid


# ---- 960 ----
def _del3_ref(strs):
    m = len(strs[0])
    for k in range(m + 1):
        for dele in itertools.combinations(range(m), k):
            d = set(dele)
            if all(
                list(r) == sorted(r)
                for r in ("".join(c for i, c in enumerate(s) if i not in d) for s in strs)
            ):
                return k


def test_960_examples():
    s = sol("960-delete-columns-to-make-sorted-iii", "delete-columns-to-make-sorted-iii")
    assert s.minDeletionSize(["babca", "bbazb"]) == 3
    assert s.minDeletionSize(["edcba"]) == 4
    assert s.minDeletionSize(["ghi", "def", "abc"]) == 0


def test_960_random():
    s = sol("960-delete-columns-to-make-sorted-iii", "delete-columns-to-make-sorted-iii")
    rng = random.Random(960)
    for _ in range(200):
        n, m = rng.randint(1, 3), rng.randint(1, 8)
        strs = ["".join(rng.choice("abc") for _ in range(m)) for _ in range(n)]
        assert s.minDeletionSize(strs) == _del3_ref(strs), strs


# ---- 961 ----
def test_961_examples():
    s = sol("961-n-repeated-element-in-size-2n-array", "n-repeated-element-in-size-2n-array")
    assert s.repeatedNTimes([1, 2, 3, 3]) == 3
    assert s.repeatedNTimes([2, 1, 2, 5, 3, 2]) == 2
    assert s.repeatedNTimes([5, 1, 5, 2, 5, 3, 5, 4]) == 5


def test_961_random():
    s = sol("961-n-repeated-element-in-size-2n-array", "n-repeated-element-in-size-2n-array")
    rng = random.Random(961)
    for _ in range(200):
        n = rng.randint(2, 20)
        vals = rng.sample(range(10000), n + 1)
        nums = [vals[0]] * n + vals[1:]
        rng.shuffle(nums)
        assert s.repeatedNTimes(nums) == vals[0]


# ---- 962 ----
def _ramp_ref(nums):
    best = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] <= nums[j]:
                best = max(best, j - i)
    return best


def test_962_examples():
    s = sol("962-maximum-width-ramp", "maximum-width-ramp")
    assert s.maxWidthRamp([6, 0, 8, 2, 1, 5]) == 4
    assert s.maxWidthRamp([9, 8, 1, 0, 1, 9, 4, 0, 4, 1]) == 7
    assert s.maxWidthRamp([5, 4, 3, 2]) == 0


def test_962_random():
    s = sol("962-maximum-width-ramp", "maximum-width-ramp")
    rng = random.Random(962)
    for _ in range(300):
        nums = [rng.randint(0, 10) for _ in range(rng.randint(2, 15))]
        assert s.maxWidthRamp(nums) == _ramp_ref(nums), nums
