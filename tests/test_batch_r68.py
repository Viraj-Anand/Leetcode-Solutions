"""Tests for 828-835."""
import random
from collections import Counter, deque
from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_828():
    s = _sol("828-count-unique-characters-of-all-substrings-of-a-given-string",
             "count-unique-characters-of-all-substrings-of-a-given-string")
    assert s.uniqueLetterString("ABC") == 10
    assert s.uniqueLetterString("ABA") == 8
    assert s.uniqueLetterString("LEETCODE") == 92
    rng = random.Random(828)
    for _ in range(100):
        t = "".join(rng.choice("ABC") for _ in range(rng.randint(1, 12)))
        exp = sum(sum(1 for v in Counter(t[i:j]).values() if v == 1)
                  for i in range(len(t)) for j in range(i + 1, len(t) + 1))
        assert s.uniqueLetterString(t) == exp


def test_829():
    s = _sol("829-consecutive-numbers-sum", "consecutive-numbers-sum")
    assert s.consecutiveNumbersSum(5) == 2
    assert s.consecutiveNumbersSum(9) == 3
    assert s.consecutiveNumbersSum(15) == 4
    for n in range(1, 200):
        exp = sum(1 for a in range(1, n + 1) for b in range(a, n + 1)
                  if (a + b) * (b - a + 1) // 2 == n)
        assert s.consecutiveNumbersSum(n) == exp


def test_830():
    s = _sol("830-positions-of-large-groups", "positions-of-large-groups")
    assert s.largeGroupPositions("abbxxxxzzy") == [[3, 6]]
    assert s.largeGroupPositions("abc") == []
    assert s.largeGroupPositions("abcdddeeeeaabbbcd") == [[3, 5], [6, 9], [12, 14]]
    rng = random.Random(830)
    for _ in range(100):
        t = "".join(rng.choice("ab") for _ in range(rng.randint(1, 15)))
        exp = []
        for i in range(len(t)):
            if (i == 0 or t[i - 1] != t[i]):
                j = i
                while j + 1 < len(t) and t[j + 1] == t[i]:
                    j += 1
                if j - i >= 2:
                    exp.append([i, j])
        assert s.largeGroupPositions(t) == exp


def test_831():
    s = _sol("831-masking-personal-information", "masking-personal-information")
    assert s.maskPII("LeetCode@LeetCode.com") == "l*****e@leetcode.com"
    assert s.maskPII("AB@qq.com") == "a*****b@qq.com"
    assert s.maskPII("1(234)567-890") == "***-***-7890"
    assert s.maskPII("86-(10)12345678") == "+**-***-***-5678"
    assert s.maskPII("+1 (501) 339-4567") == "+*-***-***-4567"


def test_832():
    s = _sol("832-flipping-an-image", "flipping-an-image")
    assert s.flipAndInvertImage([[1, 1, 0], [1, 0, 1], [0, 0, 0]]) == [[1, 0, 0], [0, 1, 0], [1, 1, 1]]
    assert s.flipAndInvertImage([[1, 1, 0, 0], [1, 0, 0, 1], [0, 1, 1, 1], [1, 0, 1, 0]]) == \
        [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1], [1, 0, 1, 0]]
    assert s.flipAndInvertImage([[0]]) == [[1]]


def test_833():
    s = _sol("833-find-and-replace-in-string", "find-and-replace-in-string")
    assert s.findReplaceString("abcd", [0, 2], ["a", "cd"], ["eee", "ffff"]) == "eeebffff"
    assert s.findReplaceString("abcd", [0, 2], ["ab", "ec"], ["eee", "ffff"]) == "eeecd"
    assert s.findReplaceString("abcd", [2, 0], ["cd", "a"], ["X", "YY"]) == "YYbX"


def _dist_brute(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    res = []
    for r in range(n):
        d = {r: 0}
        q = deque([r])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in d:
                    d[v] = d[u] + 1
                    q.append(v)
        res.append(sum(d.values()))
    return res


def test_834():
    s = _sol("834-sum-of-distances-in-tree", "sum-of-distances-in-tree")
    assert s.sumOfDistancesInTree(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]]) == [8, 12, 6, 10, 10, 10]
    assert s.sumOfDistancesInTree(1, []) == [0]
    assert s.sumOfDistancesInTree(2, [[1, 0]]) == [1, 1]
    rng = random.Random(834)
    for _ in range(100):
        n = rng.randint(1, 15)
        edges = [[rng.randrange(i), i] for i in range(1, n)]
        assert s.sumOfDistancesInTree(n, edges) == _dist_brute(n, edges)


def test_835():
    s = _sol("835-image-overlap", "image-overlap")
    assert s.largestOverlap([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]) == 3
    assert s.largestOverlap([[1]], [[1]]) == 1
    assert s.largestOverlap([[0]], [[0]]) == 0
    rng = random.Random(835)
    for _ in range(50):
        n = rng.randint(1, 5)
        a = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
        b = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
        best = 0
        for dx in range(-n + 1, n):
            for dy in range(-n + 1, n):
                c = sum(a[i][j] and b[i + dx][j + dy] for i in range(n) for j in range(n)
                        if 0 <= i + dx < n and 0 <= j + dy < n)
                best = max(best, c)
        assert s.largestOverlap(a, b) == best
