"""Tests for 383, 384, 386, 390, 391, 392, 393, 395."""
import random
from collections import Counter
from functools import lru_cache

from helpers import load_solution


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


def test_ransom_note():
    s = _sol("383-ransom-note", "ransom-note")
    assert s.canConstruct("a", "b") is False
    assert s.canConstruct("aa", "ab") is False
    assert s.canConstruct("aa", "aab") is True
    assert s.canConstruct("", "") is True
    rng = random.Random(383)
    for _ in range(200):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 6)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))
        assert s.canConstruct(a, b) == (not (Counter(a) - Counter(b)))


def test_shuffle_an_array():
    path = "384-shuffle-an-array/shuffle-an-array.py"
    nums = [1, 2, 3]
    s = load_solution(path, nums)
    seen = Counter()
    for _ in range(6000):
        r = s.shuffle()
        assert sorted(r) == [1, 2, 3]
        seen[tuple(r)] += 1
        assert s.reset() == [1, 2, 3]
    assert len(seen) == 6
    assert all(800 < c < 1200 for c in seen.values())
    nums.append(9)  # constructor must copy
    assert s.reset() == [1, 2, 3]
    assert load_solution(path, [7]).shuffle() == [7]


def test_lexicographical_numbers():
    s = _sol("386-lexicographical-numbers", "lexicographical-numbers")
    assert s.lexicalOrder(13) == [1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9]
    assert s.lexicalOrder(2) == [1, 2]
    assert s.lexicalOrder(1) == [1]
    for n in list(range(1, 300)) + [999, 1000, 1001, 5000, 49999]:
        assert s.lexicalOrder(n) == sorted(range(1, n + 1), key=str)


def test_elimination_game():
    s = _sol("390-elimination-game", "elimination-game")

    def brute(n):
        arr, left = list(range(1, n + 1)), True
        while len(arr) > 1:
            arr = arr[1::2] if left else arr[::-1][1::2][::-1]
            left = not left
        return arr[0]

    assert s.lastRemaining(9) == 6
    assert s.lastRemaining(1) == 1
    for n in range(1, 400):
        assert s.lastRemaining(n) == brute(n)
    assert s.lastRemaining(10**9) == 534765398


def test_perfect_rectangle():
    s = _sol("391-perfect-rectangle", "perfect-rectangle")
    assert s.isRectangleCover([[1, 1, 3, 3], [3, 1, 4, 2], [3, 2, 4, 4], [1, 3, 2, 4], [2, 3, 3, 4]]) is True
    assert s.isRectangleCover([[1, 1, 2, 3], [1, 3, 2, 4], [3, 1, 4, 2], [3, 2, 4, 4]]) is False  # gap
    assert s.isRectangleCover([[1, 1, 3, 3], [3, 1, 4, 2], [1, 3, 2, 4], [2, 2, 4, 4]]) is False  # overlap
    assert s.isRectangleCover([[0, 0, 1, 1]]) is True
    assert s.isRectangleCover([[0, 0, 1, 1], [0, 0, 1, 1]]) is False
    assert s.isRectangleCover([[0, 0, 2, 2], [1, 1, 3, 3]]) is False
    rng = random.Random(391)
    for _ in range(300):
        # random cover on a small grid vs brute-force cell counting
        rects = [[x, y, x + rng.randint(1, 2), y + rng.randint(1, 2)]
                 for x, y in ((rng.randint(0, 3), rng.randint(0, 3)) for _ in range(rng.randint(1, 5)))]
        cells = Counter((i, j) for a, b, c, d in rects for i in range(a, c) for j in range(b, d))
        xs = [i for i, _ in cells]
        ys = [j for _, j in cells]
        full = all(cells.get((i, j)) == 1 for i in range(min(xs), max(xs) + 1) for j in range(min(ys), max(ys) + 1))
        assert s.isRectangleCover(rects) == full


def test_is_subsequence():
    s = _sol("392-is-subsequence", "is-subsequence")
    assert s.isSubsequence("abc", "ahbgdc") is True
    assert s.isSubsequence("axc", "ahbgdc") is False
    assert s.isSubsequence("", "") is True
    assert s.isSubsequence("", "abc") is True
    assert s.isSubsequence("a", "") is False
    rng = random.Random(392)
    for _ in range(300):
        a = "".join(rng.choice("ab") for _ in range(rng.randint(0, 5)))
        b = "".join(rng.choice("ab") for _ in range(rng.randint(0, 9)))

        @lru_cache(None)
        def rec(i, j):
            return i == len(a) or (j < len(b) and (rec(i + 1, j + 1) if a[i] == b[j] else False) or
                                   (i < len(a) and j < len(b) and rec(i, j + 1)))
        assert s.isSubsequence(a, b) == bool(rec(0, 0))


def test_utf_8_validation():
    s = _sol("393-utf-8-validation", "utf-8-validation")
    assert s.validUtf8([197, 130, 1]) is True
    assert s.validUtf8([235, 140, 4]) is False
    assert s.validUtf8([1]) is True
    assert s.validUtf8([255]) is False
    assert s.validUtf8([145]) is False  # stray continuation byte
    assert s.validUtf8([230, 136, 145]) is True
    assert s.validUtf8([240, 162, 138, 147, 145]) is False
    assert s.validUtf8([248, 130, 130, 130]) is False  # 5-byte lead
    assert s.validUtf8([197]) is False  # truncated
    assert s.validUtf8([256 + 197, 130]) is True  # only low 8 bits count


def test_longest_substring_with_at_least_k_repeating_characters():
    s = _sol("395-longest-substring-with-at-least-k-repeating-characters",
             "longest-substring-with-at-least-k-repeating-characters")
    assert s.longestSubstring("aaabb", 3) == 3
    assert s.longestSubstring("ababbc", 2) == 5
    assert s.longestSubstring("a", 2) == 0
    assert s.longestSubstring("abc", 1) == 3
    rng = random.Random(395)
    for _ in range(300):
        t = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 14)))
        k = rng.randint(1, 4)
        exp = max((j - i for i in range(len(t)) for j in range(i + 1, len(t) + 1)
                   if all(v >= k for v in Counter(t[i:j]).values())), default=0)
        assert s.longestSubstring(t, k) == exp
