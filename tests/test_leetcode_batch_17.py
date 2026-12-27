import importlib.util
import itertools
import random
from pathlib import Path

from helpers import build_tree, load_solution

ROOT = Path(__file__).resolve().parent.parent


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


# 114 ---------------------------------------------------------------
def _chain(root):
    out = []
    while root:
        assert root.left is None
        out.append(root.val)
        root = root.right
    return out


def test_flatten_binary_tree():
    sol = _sol("114-flatten-binary-tree-to-linked-list", "flatten-binary-tree-to-linked-list")
    root = build_tree([1, 2, 5, 3, 4, None, 6])
    sol.flatten(root)
    assert _chain(root) == [1, 2, 3, 4, 5, 6]
    root = build_tree([0])
    sol.flatten(root)
    assert _chain(root) == [0]
    assert sol.flatten(None) is None


# 162 ---------------------------------------------------------------
def test_find_peak_element():
    sol = _sol("162-find-peak-element", "find-peak-element")
    rng = random.Random(1)
    for nums in ([1], [1, 2], [2, 1], [1, 2, 3, 1], [1, 2, 1, 3, 5, 6, 4]):
        i = sol.findPeakElement(nums)
        assert (i == 0 or nums[i] > nums[i - 1]) and (i == len(nums) - 1 or nums[i] > nums[i + 1])
    for _ in range(200):
        nums = [rng.randint(-50, 50) for _ in range(rng.randint(1, 15))]
        nums = [x for x, _ in itertools.groupby(nums)]
        i = sol.findPeakElement(nums)
        assert (i == 0 or nums[i] > nums[i - 1]) and (i == len(nums) - 1 or nums[i] > nums[i + 1])


# 231 ---------------------------------------------------------------
def test_power_of_two():
    sol = _sol("231-power-of-two", "power-of-two")
    for n in (1, 2, 16, 1024, 2 ** 30):
        assert sol.isPowerOfTwo(n) is True
    for n in (0, 3, 6, -1, -2, -16, 2 ** 31 - 1):
        assert sol.isPowerOfTwo(n) is False


# 232 ---------------------------------------------------------------
def test_queue_using_stacks():
    q = _sol("232-implement-queue-using-stacks", "implement-queue-using-stacks", class_name="MyQueue")
    assert q.empty() is True
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    q.push(3)
    assert q.pop() == 2
    assert q.empty() is False
    assert q.pop() == 3
    assert q.empty() is True


# 239 ---------------------------------------------------------------
def test_sliding_window_maximum():
    sol = _sol("239-sliding-window-maximum", "sliding-window-maximum")
    assert sol.maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sol.maxSlidingWindow([1], 1) == [1]
    assert sol.maxSlidingWindow([9, 8, 7], 2) == [9, 8]
    assert sol.maxSlidingWindow([1, 2, 3], 3) == [3]
    rng = random.Random(2)
    for _ in range(100):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 20))]
        k = rng.randint(1, len(nums))
        want = [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]
        assert sol.maxSlidingWindow(nums, k) == want


# 240 ---------------------------------------------------------------
def test_search_2d_matrix_ii():
    sol = _sol("240-search-a-2d-matrix-ii", "search-a-2d-matrix-ii")
    m = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
    assert sol.searchMatrix(m, 5) is True
    assert sol.searchMatrix(m, 20) is False
    for row in m:
        for v in row:
            assert sol.searchMatrix(m, v) is True
    assert sol.searchMatrix([[1]], 1) is True
    assert sol.searchMatrix([[1]], 2) is False
    assert sol.searchMatrix([[]], 1) is False


# 278 ---------------------------------------------------------------
def _load_with_api(bad, calls):
    path = ROOT / "278-first-bad-version" / "first-bad-version.py"
    spec = importlib.util.spec_from_file_location("first_bad_version", path)
    module = importlib.util.module_from_spec(spec)

    def isBadVersion(v):
        calls.append(v)
        return v >= bad

    module.isBadVersion = isBadVersion
    spec.loader.exec_module(module)
    return module.Solution()


def test_first_bad_version():
    for n, bad in [(5, 4), (1, 1), (10, 1), (10, 10), (2 ** 31 - 1, 2 ** 31 - 1), (2 ** 31 - 1, 12345)]:
        calls = []
        assert _load_with_api(bad, calls).firstBadVersion(n) == bad
        assert len(calls) <= 32


# 1046 --------------------------------------------------------------
def test_last_stone_weight():
    sol = _sol("1046-last-stone-weight", "last-stone-weight")
    assert sol.lastStoneWeight([2, 7, 4, 1, 8, 1]) == 1
    assert sol.lastStoneWeight([1]) == 1
    assert sol.lastStoneWeight([3, 3]) == 0
    assert sol.lastStoneWeight([5, 5, 5, 5]) == 0
