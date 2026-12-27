"""Tests for 836-840, 842-844."""
import random
from itertools import permutations
from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_836():
    s = _sol("836-rectangle-overlap", "rectangle-overlap")
    assert s.isRectangleOverlap([0, 0, 2, 2], [1, 1, 3, 3]) is True
    assert s.isRectangleOverlap([0, 0, 1, 1], [1, 0, 2, 1]) is False
    assert s.isRectangleOverlap([0, 0, 1, 1], [2, 2, 3, 3]) is False
    rng = random.Random(836)

    def rect():
        x, y = rng.randint(0, 6), rng.randint(0, 6)
        return [x, y, x + rng.randint(1, 4), y + rng.randint(1, 4)]

    for _ in range(300):
        a, b = rect(), rect()
        cells = lambda r: {(i, j) for i in range(r[0], r[2]) for j in range(r[1], r[3])}
        assert s.isRectangleOverlap(a, b) == bool(cells(a) & cells(b))


def test_837():
    s = _sol("837-new-21-game", "new-21-game")
    assert s.new21Game(10, 1, 10) == 1.0
    assert s.new21Game(6, 1, 10) == 0.6
    assert abs(s.new21Game(21, 17, 10) - 0.73278) < 1e-5
    assert s.new21Game(0, 0, 1) == 1.0
    rng = random.Random(837)
    for _ in range(100):
        k, m = rng.randint(0, 12), rng.randint(1, 8)
        n = rng.randint(0, k + m)
        # exact brute force: probability of final score <= n
        memo = {}

        def f(p):
            if p >= k:
                return 1.0 if p <= n else 0.0
            if p not in memo:
                memo[p] = sum(f(p + d) for d in range(1, m + 1)) / m
            return memo[p]

        assert abs(s.new21Game(n, k, m) - f(0)) < 1e-9


def test_838():
    s = _sol("838-push-dominoes", "push-dominoes")
    assert s.pushDominoes("RR.L") == "RR.L"
    assert s.pushDominoes(".L.R...LR..L..") == "LL.RR.LLRRLL.."
    assert s.pushDominoes("...") == "..."
    assert s.pushDominoes("R") == "R"
    rng = random.Random(838)

    def brute(d):
        d = list(d)
        while True:
            nd = d[:]
            for i, c in enumerate(d):
                if c != ".":
                    continue
                l = i > 0 and d[i - 1] == "R"
                r = i < len(d) - 1 and d[i + 1] == "L"
                if l != r:
                    nd[i] = "R" if l else "L"
            if nd == d:
                return "".join(d)
            d = nd

    for _ in range(300):
        t = "".join(rng.choice("L.R..") for _ in range(rng.randint(1, 14)))
        assert s.pushDominoes(t) == brute(t), t


def test_839():
    s = _sol("839-similar-string-groups", "similar-string-groups")
    assert s.numSimilarGroups(["tars", "rats", "arts", "star"]) == 2
    assert s.numSimilarGroups(["omv", "ovm"]) == 1
    assert s.numSimilarGroups(["abc"]) == 1
    rng = random.Random(839)

    def sim(a, b):
        return sum(x != y for x, y in zip(a, b)) in (0, 2)

    for _ in range(100):
        strs = list({"".join(p) for p in rng.sample(list(permutations("abcd")), rng.randint(1, 10))})
        seen, groups = set(), 0
        for i in range(len(strs)):
            if i in seen:
                continue
            groups += 1
            stack = [i]
            seen.add(i)
            while stack:
                u = stack.pop()
                for v in range(len(strs)):
                    if v not in seen and sim(strs[u], strs[v]):
                        seen.add(v)
                        stack.append(v)
        assert s.numSimilarGroups(strs) == groups


def test_840():
    s = _sol("840-magic-squares-in-grid", "magic-squares-in-grid")
    assert s.numMagicSquaresInside([[4, 3, 8, 4], [9, 5, 1, 9], [2, 7, 6, 2]]) == 1
    assert s.numMagicSquaresInside([[8]]) == 0
    assert s.numMagicSquaresInside([[5, 5, 5], [5, 5, 5], [5, 5, 5]]) == 0
    rng = random.Random(840)
    magic = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    for _ in range(100):
        m, n = rng.randint(3, 6), rng.randint(3, 6)
        g = [[rng.randint(0, 9) for _ in range(n)] for _ in range(m)]
        if rng.random() < 0.7:
            r, c = rng.randint(0, m - 3), rng.randint(0, n - 3)
            for i in range(3):
                for j in range(3):
                    g[r + i][c + j] = magic[i][j]
        cnt = 0
        for r in range(m - 2):
            for c in range(n - 2):
                b = [[g[r + i][c + j] for j in range(3)] for i in range(3)]
                flat = sorted(x for row in b for x in row)
                ok = flat == list(range(1, 10))
                ok = ok and all(sum(row) == 15 for row in b)
                ok = ok and all(sum(b[i][j] for i in range(3)) == 15 for j in range(3))
                ok = ok and b[0][0] + b[1][1] + b[2][2] == 15 and b[0][2] + b[1][1] + b[2][0] == 15
                cnt += ok
        assert s.numMagicSquaresInside(g) == cnt


def test_842():
    s = _sol("842-split-array-into-fibonacci-sequence", "split-array-into-fibonacci-sequence")
    assert s.splitIntoFibonacci("1101111") == [11, 0, 11, 11]
    assert s.splitIntoFibonacci("112358130") == []
    assert s.splitIntoFibonacci("0123") == []
    assert s.splitIntoFibonacci("123456579") == [123, 456, 579]
    assert s.splitIntoFibonacci("539834657215398346785398346991079669377161950407626991734534318677529701785098211336528511") == []
    rng = random.Random(842)

    def valid(num, res):
        if len(res) < 3 or "".join(map(str, res)) != num:
            return False
        if any(x < 0 or x >= 2 ** 31 for x in res):
            return False
        return all(res[i] + res[i + 1] == res[i + 2] for i in range(len(res) - 2))

    def exists(num):
        n = len(num)
        for i in range(1, n):
            for j in range(i + 1, n):
                a, b = num[:i], num[i:j]
                if (len(a) > 1 and a[0] == "0") or (len(b) > 1 and b[0] == "0"):
                    continue
                x, y = int(a), int(b)
                seq, pos = [x, y], j
                while pos < n:
                    z = seq[-1] + seq[-2]
                    t = str(z)
                    if z >= 2 ** 31 or not num.startswith(t, pos):
                        break
                    seq.append(z)
                    pos += len(t)
                if pos == n and len(seq) >= 3 and x < 2 ** 31 and y < 2 ** 31:
                    return True
        return False

    for _ in range(300):
        if rng.random() < 0.5:
            a, b = rng.randint(0, 20), rng.randint(0, 20)
            seq = [a, b]
            for _ in range(rng.randint(1, 4)):
                seq.append(seq[-1] + seq[-2])
            num = "".join(map(str, seq))
        else:
            num = "".join(rng.choice("0123") for _ in range(rng.randint(1, 10)))
        res = s.splitIntoFibonacci(num)
        if res:
            assert valid(num, res), (num, res)
        else:
            assert not exists(num), num


class _Master:
    def __init__(self, secret, words):
        self.secret, self.words, self.calls, self.found = secret, set(words), 0, False

    def guess(self, w):
        self.calls += 1
        if w not in self.words:
            return -1
        if w == self.secret:
            self.found = True
        return sum(a == b for a, b in zip(w, self.secret))


def test_843():
    s = _sol("843-guess-the-word", "guess-the-word")
    words = ["acckzz", "ccbazz", "eiowzz", "abcczz"]
    m = _Master("acckzz", words)
    s.findSecretWord(words, m)
    assert m.found and m.calls <= 10
    rng = random.Random(843)
    for _ in range(40):
        ws = list({"".join(rng.choice("abcdefghij") for _ in range(6)) for _ in range(rng.randint(1, 30))})
        secret = rng.choice(ws)
        m = _Master(secret, ws)
        s.findSecretWord(ws, m)
        assert m.found and m.calls <= 30
    # LeetCode-sized case: 100 words must be solved within 10 guesses
    for seed in range(5):
        r = random.Random(seed)
        ws = list({"".join(r.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(6)) for _ in range(100)})
        for secret in ws[:10]:
            m = _Master(secret, ws)
            s.findSecretWord(ws, m)
            assert m.found and m.calls <= 10


def test_844():
    s = _sol("844-backspace-string-compare", "backspace-string-compare")
    assert s.backspaceCompare("ab#c", "ad#c") is True
    assert s.backspaceCompare("ab##", "c#d#") is True
    assert s.backspaceCompare("a#c", "b") is False
    assert s.backspaceCompare("#", "") is True
    rng = random.Random(844)

    def build(t):
        out = []
        for c in t:
            if c == "#":
                if out:
                    out.pop()
            else:
                out.append(c)
        return "".join(out)

    for _ in range(500):
        a = "".join(rng.choice("ab#") for _ in range(rng.randint(1, 10)))
        b = "".join(rng.choice("ab#") for _ in range(rng.randint(1, 10)))
        assert s.backspaceCompare(a, b) == (build(a) == build(b)), (a, b)
