"""Tests for 388, 396, 397, 398, 400, 401, 402, 403."""

import random
from collections import Counter

from helpers import load_solution


def _p(folder):
    return f"{folder}/{folder.split('-', 1)[1]}.py"


def test_longest_absolute_file_path():
    s = load_solution(_p("388-longest-absolute-file-path"))
    assert s.lengthLongestPath("dir\n\tsubdir1\n\tsubdir2\n\t\tfile.ext") == 20
    assert s.lengthLongestPath(
        "dir\n\tsubdir1\n\t\tfile1.ext\n\t\tsubsubdir1\n\tsubdir2\n\t\tsubsubdir2\n\t\t\tfile2.ext") == 32
    assert s.lengthLongestPath("a") == 0
    assert s.lengthLongestPath("file.txt") == 8
    assert s.lengthLongestPath("a\n\tb.txt\na2\n\tb2.txt") == 9


def _rotate_brute(nums):
    n = len(nums)
    return max(sum(i * v for i, v in enumerate(nums[-k:] + nums[:-k] if k else nums)) for k in range(n))


def test_rotate_function():
    s = load_solution(_p("396-rotate-function"))
    assert s.maxRotateFunction([4, 3, 2, 6]) == 26
    assert s.maxRotateFunction([100]) == 0
    rng = random.Random(396)
    for _ in range(200):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(1, 9))]
        assert s.maxRotateFunction(nums) == _rotate_brute(nums)


def _bfs_replace(n):
    from collections import deque
    seen, q = {n}, deque([(n, 0)])
    while q:
        v, d = q.popleft()
        if v == 1:
            return d
        for w in ((v // 2,) if v % 2 == 0 else (v + 1, v - 1)):
            if w not in seen:
                seen.add(w)
                q.append((w, d + 1))


def test_integer_replacement():
    s = load_solution(_p("397-integer-replacement"))
    assert s.integerReplacement(8) == 3
    assert s.integerReplacement(7) == 4
    assert s.integerReplacement(4) == 2
    assert s.integerReplacement(1) == 0
    assert s.integerReplacement(2**31 - 1) == 32
    for n in range(1, 500):
        assert s.integerReplacement(n) == _bfs_replace(n)


def test_random_pick_index():
    nums = [1, 2, 3, 3, 3]
    s = load_solution(_p("398-random-pick-index"), nums, class_name="Solution")
    assert s.pick(1) == 0
    assert s.pick(2) == 1
    random.seed(398)
    counts = Counter(s.pick(3) for _ in range(3000))
    assert set(counts) == {2, 3, 4}
    assert all(800 < c < 1200 for c in counts.values())


def test_nth_digit():
    s = load_solution(_p("400-nth-digit"))
    assert s.findNthDigit(3) == 3
    assert s.findNthDigit(11) == 0
    assert s.findNthDigit(2**31 - 1) == 2
    seq = "".join(str(i) for i in range(1, 2000))
    for n in range(1, len(seq) + 1):
        assert s.findNthDigit(n) == int(seq[n - 1])


def test_binary_watch():
    s = load_solution(_p("401-binary-watch"))
    assert sorted(s.readBinaryWatch(1)) == sorted(
        ["0:01", "0:02", "0:04", "0:08", "0:16", "0:32", "1:00", "2:00", "4:00", "8:00"])
    assert s.readBinaryWatch(0) == ["0:00"]
    assert s.readBinaryWatch(9) == []
    assert sorted(s.readBinaryWatch(8)) == sorted(
        f"{h}:{m:02d}" for h in range(12) for m in range(60) if bin(h).count("1") + bin(m).count("1") == 8)
    assert "11:59" in s.readBinaryWatch(8)


def _remove_brute(num, k):
    from itertools import combinations
    n = len(num)
    if k >= n:
        return "0"
    best = min(int("".join(c)) for c in combinations(num, n - k))
    return str(best)


def test_remove_k_digits():
    s = load_solution(_p("402-remove-k-digits"))
    assert s.removeKdigits("1432219", 3) == "1219"
    assert s.removeKdigits("10200", 1) == "200"
    assert s.removeKdigits("10", 2) == "0"
    assert s.removeKdigits("112", 1) == "11"
    assert s.removeKdigits("9", 1) == "0"
    rng = random.Random(402)
    for _ in range(300):
        num = "".join(rng.choice("0123456789") for _ in range(rng.randint(1, 8)))
        k = rng.randint(0, len(num))
        assert s.removeKdigits(num, k) == _remove_brute(num, k)


def _frog_brute(stones):
    pos, last = set(stones), stones[-1]

    def go(p, k):
        if p == last:
            return True
        return any(st > 0 and p + st in pos and go(p + st, st) for st in (k - 1, k, k + 1))

    return go(0, 0) if len(stones) > 1 and stones[1] == 1 else len(stones) == 1


def test_frog_jump():
    s = load_solution(_p("403-frog-jump"))
    assert s.canCross([0, 1, 3, 5, 6, 8, 12, 17]) is True
    assert s.canCross([0, 1, 2, 3, 4, 8, 9, 11]) is False
    assert s.canCross([0, 2]) is False
    assert s.canCross([0, 1]) is True
    rng = random.Random(403)
    for _ in range(300):
        stones = [0] + sorted(rng.sample(range(1, 30), rng.randint(1, 12)))
        assert s.canCross(stones) == _frog_brute(stones)
