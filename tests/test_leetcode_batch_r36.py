"""Tests for 316, 318, 319, 321, 324, 326, 327, 329."""
import itertools
import random

from helpers import load_solution


def test_remove_duplicate_letters():
    s = load_solution("316-remove-duplicate-letters/remove-duplicate-letters.py")
    assert s.removeDuplicateLetters("bcabc") == "abc"
    assert s.removeDuplicateLetters("cbacdcbc") == "acdb"
    assert s.removeDuplicateLetters("a") == "a"
    rng = random.Random(316)
    for _ in range(200):
        w = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 9)))
        letters = sorted(set(w))
        best = None
        for perm in itertools.permutations(letters):
            cand = "".join(perm)
            it = iter(w)
            if all(c in it for c in cand):  # subsequence check
                best = cand
                break  # permutations come out in lexicographic order
        assert s.removeDuplicateLetters(w) == best


def test_max_product_word_lengths():
    s = load_solution("318-maximum-product-of-word-lengths/maximum-product-of-word-lengths.py")
    assert s.maxProduct(["abcw", "baz", "foo", "bar", "xtfn", "abcdef"]) == 16
    assert s.maxProduct(["a", "ab", "abc", "d", "cd", "bcd", "abcd"]) == 4
    assert s.maxProduct(["a", "aa", "aaa", "aaaa"]) == 0
    rng = random.Random(318)
    for _ in range(200):
        ws = ["".join(rng.choice("abcdef") for _ in range(rng.randint(1, 5)))
              for _ in range(rng.randint(2, 8))]
        want = max((len(a) * len(b) for a, b in itertools.combinations(ws, 2)
                    if not set(a) & set(b)), default=0)
        assert s.maxProduct(ws) == want


def test_bulb_switcher():
    s = load_solution("319-bulb-switcher/bulb-switcher.py")
    assert s.bulbSwitch(3) == 1
    assert s.bulbSwitch(0) == 0
    assert s.bulbSwitch(1) == 1
    assert s.bulbSwitch(10**9) == 31622
    for n in range(0, 120):
        bulbs = [False] * (n + 1)
        for r in range(1, n + 1):
            for k in range(r, n + 1, r):
                bulbs[k] = not bulbs[k]
        assert s.bulbSwitch(n) == sum(bulbs)


def test_create_maximum_number():
    s = load_solution("321-create-maximum-number/create-maximum-number.py")
    assert s.maxNumber([3, 4, 6, 5], [9, 1, 2, 5, 8, 3], 5) == [9, 8, 6, 5, 3]
    assert s.maxNumber([6, 7], [6, 0, 4], 5) == [6, 7, 6, 0, 4]
    assert s.maxNumber([3, 9], [8, 9], 3) == [9, 8, 9]
    rng = random.Random(321)

    def brute(a, b, k):
        best = []
        for i in range(k + 1):
            if i > len(a) or k - i > len(b):
                continue
            for ca in itertools.combinations(a, i):
                for cb in itertools.combinations(b, k - i):
                    # every interleaving of ca and cb
                    for pos in itertools.combinations(range(k), i):
                        out, x, y = [], 0, 0
                        for t in range(k):
                            if t in pos:
                                out.append(ca[x]); x += 1
                            else:
                                out.append(cb[y]); y += 1
                        best = max(best, out)
        return best

    for _ in range(150):
        a = [rng.randint(0, 3) for _ in range(rng.randint(1, 5))]
        b = [rng.randint(0, 3) for _ in range(rng.randint(1, 5))]
        k = rng.randint(1, len(a) + len(b))
        assert s.maxNumber(a, b, k) == brute(a, b, k)


def is_wiggle(a):
    return all((a[i - 1] < a[i]) if i % 2 else (a[i - 1] > a[i]) for i in range(1, len(a)))


def test_wiggle_sort_ii():
    s = load_solution("324-wiggle-sort-ii/wiggle-sort-ii.py")
    rng = random.Random(324)
    cases = [[1, 5, 1, 1, 6, 4], [1, 3, 2, 2, 3, 1], [1], [1, 2], [4, 5, 5, 6]]
    for _ in range(300):
        cases.append([rng.randint(0, 6) for _ in range(rng.randint(1, 12))])
    for arr in cases:
        # skip inputs with no valid answer (guaranteed not to occur on LeetCode)
        if len(arr) <= 8 and not any(is_wiggle(list(p)) for p in set(itertools.permutations(arr))):
            continue
        if len(arr) > 8 and any(arr.count(v) > len(arr) // 2 for v in set(arr)):
            continue
        nums = list(arr)
        assert s.wiggleSort(nums) is None
        assert sorted(nums) == sorted(arr)
        assert is_wiggle(nums)


def test_power_of_three():
    s = load_solution("326-power-of-three/power-of-three.py")
    assert s.isPowerOfThree(27) is True
    assert s.isPowerOfThree(0) is False
    assert s.isPowerOfThree(-1) is False
    assert s.isPowerOfThree(1) is True
    assert s.isPowerOfThree(45) is False
    assert s.isPowerOfThree(3**19) is True
    assert s.isPowerOfThree(2**31 - 1) is False
    powers = {3**i for i in range(20)}
    for n in range(-5, 3000):
        assert s.isPowerOfThree(n) == (n in powers)


def test_count_of_range_sum():
    s = load_solution("327-count-of-range-sum/count-of-range-sum.py")
    assert s.countRangeSum([-2, 5, -1], -2, 2) == 3
    assert s.countRangeSum([0], 0, 0) == 1
    assert s.countRangeSum([2**31 - 1, -(2**31), 2**31 - 1], -1, 0) == 2
    rng = random.Random(327)
    for _ in range(200):
        nums = [rng.randint(-8, 8) for _ in range(rng.randint(1, 20))]
        lo = rng.randint(-10, 5)
        hi = lo + rng.randint(0, 10)
        want = sum(lo <= sum(nums[i:j + 1]) <= hi
                   for i in range(len(nums)) for j in range(i, len(nums)))
        assert s.countRangeSum(nums, lo, hi) == want


def test_longest_increasing_path():
    s = load_solution("329-longest-increasing-path-in-a-matrix/longest-increasing-path-in-a-matrix.py")
    assert s.longestIncreasingPath([[9, 9, 4], [6, 6, 8], [2, 1, 1]]) == 4
    assert s.longestIncreasingPath([[3, 4, 5], [3, 2, 6], [2, 2, 1]]) == 4
    assert s.longestIncreasingPath([[1]]) == 1
    # 200x200 snake: path length 40000, would overflow a recursive DFS
    n = 200
    snake = [[(i * n + (j if i % 2 == 0 else n - 1 - j)) for j in range(n)] for i in range(n)]
    assert s.longestIncreasingPath(snake) == n * n
    rng = random.Random(329)
    for _ in range(100):
        m, k = rng.randint(1, 4), rng.randint(1, 4)
        g = [[rng.randint(0, 5) for _ in range(k)] for _ in range(m)]

        def dfs(i, j):
            best = 1
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < m and 0 <= b < k and g[a][b] > g[i][j]:
                    best = max(best, 1 + dfs(a, b))
            return best

        assert s.longestIncreasingPath(g) == max(dfs(i, j) for i in range(m) for j in range(k))
