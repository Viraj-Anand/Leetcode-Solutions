"""Tests for 330, 331, 335, 336, 342, 345, 354, 367."""
import random
from bisect import bisect_left

from helpers import load_solution


def test_patching_array():
    s = load_solution("330-patching-array/patching-array.py")
    assert s.minPatches([1, 3], 6) == 1
    assert s.minPatches([1, 5, 10], 20) == 2
    assert s.minPatches([1, 2, 2], 5) == 0
    assert s.minPatches([], 7) == 3
    assert s.minPatches([1, 2, 31, 33], 2147483647) == 28

    def brute(nums, n):
        def ok(a):
            sums = {0}
            for x in a:
                sums |= {t + x for t in sums}
            return all(v in sums for v in range(1, n + 1))
        for k in range(0, 6):
            for extra in __import__("itertools").combinations_with_replacement(range(1, n + 1), k):
                if ok(list(nums) + list(extra)):
                    return k

    rng = random.Random(330)
    for _ in range(40):
        nums = sorted(rng.randint(1, 8) for _ in range(rng.randint(0, 4)))
        n = rng.randint(1, 8)
        assert s.minPatches(nums, n) == brute(nums, n)


def test_verify_preorder_serialization():
    s = load_solution("331-verify-preorder-serialization-of-a-binary-tree/verify-preorder-serialization-of-a-binary-tree.py")
    assert s.isValidSerialization("9,3,4,#,#,1,#,#,2,#,6,#,#")
    assert not s.isValidSerialization("1,#")
    assert not s.isValidSerialization("9,#,#,1")
    assert s.isValidSerialization("#")
    assert not s.isValidSerialization("#,#")
    assert not s.isValidSerialization("1,#,#,#,#")


def test_verify_preorder_random():
    s = load_solution("331-verify-preorder-serialization-of-a-binary-tree/verify-preorder-serialization-of-a-binary-tree.py")
    rng = random.Random(331)

    def gen(depth):
        if depth == 0 or rng.random() < 0.3:
            return ["#"]
        return ["1"] + gen(depth - 1) + gen(depth - 1)

    for _ in range(50):
        toks = gen(4)
        assert s.isValidSerialization(",".join(toks))
        assert not s.isValidSerialization(",".join(toks[:-1]))
        assert not s.isValidSerialization(",".join(toks + ["#"]))


def test_self_crossing():
    s = load_solution("335-self-crossing/self-crossing.py")
    assert s.isSelfCrossing([2, 1, 1, 2])
    assert not s.isSelfCrossing([1, 2, 3, 4])
    assert s.isSelfCrossing([1, 1, 1, 2, 1])
    assert s.isSelfCrossing([1, 1, 2, 1, 1])
    assert not s.isSelfCrossing([1])
    assert not s.isSelfCrossing([3, 3, 4, 2, 2][:3])


def test_self_crossing_random():
    s = load_solution("335-self-crossing/self-crossing.py")

    def brute(d):
        x = y = 0
        seen = {(0, 0)}
        for i, step in enumerate(d):
            dx, dy = [(0, 1), (-1, 0), (0, -1), (1, 0)][i % 4]
            for _ in range(step):
                x, y = x + dx, y + dy
                if (x, y) in seen:
                    return True
                seen.add((x, y))
        return False

    rng = random.Random(335)
    for _ in range(3000):
        d = [rng.randint(1, 6) for _ in range(rng.randint(1, 9))]
        assert s.isSelfCrossing(d) == brute(d), d


def test_palindrome_pairs():
    s = load_solution("336-palindrome-pairs/palindrome-pairs.py")
    norm = lambda r: sorted(map(tuple, r))
    assert norm(s.palindromePairs(["abcd", "dcba", "lls", "s", "sssll"])) == norm([[0, 1], [1, 0], [3, 2], [2, 4]])
    assert norm(s.palindromePairs(["bat", "tab", "cat"])) == norm([[0, 1], [1, 0]])
    assert norm(s.palindromePairs(["a", ""])) == norm([[0, 1], [1, 0]])
    assert s.palindromePairs(["a"]) == []


def test_palindrome_pairs_random():
    s = load_solution("336-palindrome-pairs/palindrome-pairs.py")
    rng = random.Random(336)
    for _ in range(200):
        words = list({"".join(rng.choice("ab") for _ in range(rng.randint(0, 4))) for _ in range(rng.randint(1, 8))})
        want = sorted((i, j) for i in range(len(words)) for j in range(len(words))
                      if i != j and (words[i] + words[j]) == (words[i] + words[j])[::-1])
        got = s.palindromePairs(words)
        assert sorted(map(tuple, got)) == want, words


def test_power_of_four():
    s = load_solution("342-power-of-four/power-of-four.py")
    powers = {4 ** k for k in range(16)}
    for n in range(-5, 5000):
        assert s.isPowerOfFour(n) == (n in powers)
    assert s.isPowerOfFour(4 ** 15)
    assert not s.isPowerOfFour(2 ** 31 - 1)
    assert not s.isPowerOfFour(-(2 ** 31))
    assert not s.isPowerOfFour(2 ** 29)


def test_reverse_vowels():
    s = load_solution("345-reverse-vowels-of-a-string/reverse-vowels-of-a-string.py")
    assert s.reverseVowels("IceCreAm") == "AceCreIm"
    assert s.reverseVowels("leetcode") == "leotcede"
    assert s.reverseVowels("") == ""
    assert s.reverseVowels("bcd") == "bcd"
    rng = random.Random(345)
    for _ in range(100):
        t = "".join(rng.choice("aeiouAEIOUbcdxyz") for _ in range(rng.randint(0, 12)))
        vs = iter([c for c in t if c in "aeiouAEIOU"][::-1])
        assert s.reverseVowels(t) == "".join(next(vs) if c in "aeiouAEIOU" else c for c in t)


def test_russian_doll_envelopes():
    s = load_solution("354-russian-doll-envelopes/russian-doll-envelopes.py")
    assert s.maxEnvelopes([[5, 4], [6, 4], [6, 7], [2, 3]]) == 3
    assert s.maxEnvelopes([[1, 1], [1, 1], [1, 1]]) == 1
    assert s.maxEnvelopes([[1, 3], [1, 4], [1, 5]]) == 1
    assert s.maxEnvelopes([]) == 0
    rng = random.Random(354)
    for _ in range(200):
        e = [[rng.randint(1, 6), rng.randint(1, 6)] for _ in range(rng.randint(1, 9))]
        e2 = sorted(e)
        dp = [1] * len(e2)
        for i in range(len(e2)):
            for j in range(i):
                if e2[j][0] < e2[i][0] and e2[j][1] < e2[i][1]:
                    dp[i] = max(dp[i], dp[j] + 1)
        assert s.maxEnvelopes(e) == max(dp), e


def test_valid_perfect_square():
    s = load_solution("367-valid-perfect-square/valid-perfect-square.py")
    squares = {k * k for k in range(100)}
    for n in range(1, 10000):
        assert s.isPerfectSquare(n) == (n in squares)
    assert s.isPerfectSquare(2 ** 31 - 1) is False
    assert s.isPerfectSquare(46340 ** 2)
    assert not s.isPerfectSquare(46340 ** 2 + 1)
