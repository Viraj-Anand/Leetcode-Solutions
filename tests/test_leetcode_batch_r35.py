"""Tests for 301, 304, 306, 307, 310, 312, 313, 315."""
import random

from helpers import load_solution


def _sol(folder, slug, *args, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=class_name)


def _valid(s):
    bal = 0
    for c in s:
        bal += (c == "(") - (c == ")")
        if bal < 0:
            return False
    return bal == 0


def _brute_parens(s):
    n = len(s)
    best, out = -1, set()
    for mask in range(1 << n):
        t = "".join(c for i, c in enumerate(s) if mask >> i & 1)
        if _valid(t):
            if len(t) > best:
                best, out = len(t), {t}
            elif len(t) == best:
                out.add(t)
    return out


def test_remove_invalid_parentheses():
    s = _sol("301-remove-invalid-parentheses", "remove-invalid-parentheses")
    assert sorted(s.removeInvalidParentheses("()())()")) == ["(())()", "()()()"]
    assert sorted(s.removeInvalidParentheses("(a)())()")) == ["(a())()", "(a)()()"]
    assert s.removeInvalidParentheses(")(") == [""]
    assert s.removeInvalidParentheses("n") == ["n"]
    rng = random.Random(301)
    for _ in range(150):
        t = "".join(rng.choice("()a") for _ in range(rng.randint(1, 10)))
        res = s.removeInvalidParentheses(t)
        assert len(res) == len(set(res))
        assert set(res) == _brute_parens(t)


def test_range_sum_2d():
    m = [[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]]
    o = _sol("304-range-sum-query-2d-immutable", "range-sum-query-2d-immutable", m, class_name="NumMatrix")
    assert o.sumRegion(2, 1, 4, 3) == 8
    assert o.sumRegion(1, 1, 2, 2) == 11
    assert o.sumRegion(1, 2, 2, 4) == 12
    rng = random.Random(304)
    g = [[rng.randint(-9, 9) for _ in range(6)] for _ in range(5)]
    o = _sol("304-range-sum-query-2d-immutable", "range-sum-query-2d-immutable", g, class_name="NumMatrix")
    for _ in range(100):
        r1, r2 = sorted(rng.randrange(5) for _ in range(2))
        c1, c2 = sorted(rng.randrange(6) for _ in range(2))
        assert o.sumRegion(r1, c1, r2, c2) == sum(g[i][j] for i in range(r1, r2 + 1) for j in range(c1, c2 + 1))


def _brute_additive(num):
    n = len(num)
    for i in range(1, n):
        for j in range(i + 1, n):
            a, b = num[:i], num[i:j]
            if (len(a) > 1 and a[0] == "0") or (len(b) > 1 and b[0] == "0"):
                continue
            seq = a + b
            x, y = int(a), int(b)
            while len(seq) < n:
                x, y = y, x + y
                seq += str(y)
            if seq == num:
                return True
    return False


def test_additive_number():
    s = _sol("306-additive-number", "additive-number")
    assert s.isAdditiveNumber("112358") is True
    assert s.isAdditiveNumber("199100199") is True
    assert s.isAdditiveNumber("1023") is False
    assert s.isAdditiveNumber("000") is True
    assert s.isAdditiveNumber("11") is False
    rng = random.Random(306)
    for _ in range(400):
        t = "".join(rng.choice("0123") for _ in range(rng.randint(1, 9)))
        assert s.isAdditiveNumber(t) == _brute_additive(t), t
    assert s.isAdditiveNumber("1" + "2" + "3" + "5" + "8" + "13" + "21" + "34") is True


def test_range_sum_mutable():
    o = _sol("307-range-sum-query-mutable", "range-sum-query-mutable", [1, 3, 5], class_name="NumArray")
    assert o.sumRange(0, 2) == 9
    o.update(1, 2)
    assert o.sumRange(0, 2) == 8
    rng = random.Random(307)
    arr = [rng.randint(-20, 20) for _ in range(15)]
    o = _sol("307-range-sum-query-mutable", "range-sum-query-mutable", list(arr), class_name="NumArray")
    for _ in range(300):
        if rng.random() < 0.5:
            i, v = rng.randrange(15), rng.randint(-20, 20)
            o.update(i, v)
            arr[i] = v
        else:
            l, r = sorted(rng.randrange(15) for _ in range(2))
            assert o.sumRange(l, r) == sum(arr[l:r + 1])


def _heights(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    out = []
    for r in range(n):
        seen, level, h = {r}, [r], 0
        while level:
            nxt = [y for x in level for y in adj[x] if y not in seen]
            seen.update(nxt)
            level = nxt
            h += bool(nxt)
        out.append(h)
    return out


def test_minimum_height_trees():
    s = _sol("310-minimum-height-trees", "minimum-height-trees")
    assert s.findMinHeightTrees(1, []) == [0]
    assert sorted(s.findMinHeightTrees(2, [[0, 1]])) == [0, 1]
    assert sorted(s.findMinHeightTrees(4, [[1, 0], [1, 2], [1, 3]])) == [1]
    assert sorted(s.findMinHeightTrees(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])) == [3, 4]
    rng = random.Random(310)
    for _ in range(100):
        n = rng.randint(1, 12)
        edges = [[i, rng.randrange(i)] for i in range(1, n)]
        h = _heights(n, edges)
        assert sorted(s.findMinHeightTrees(n, edges)) == [i for i in range(n) if h[i] == min(h)]


def test_burst_balloons():
    s = _sol("312-burst-balloons", "burst-balloons")
    assert s.maxCoins([3, 1, 5, 8]) == 167
    assert s.maxCoins([1, 5]) == 10
    assert s.maxCoins([7]) == 7
    assert s.maxCoins([0, 0]) == 0

    def brute(a):
        if not a:
            return 0
        return max(brute(a[:i] + a[i + 1:]) + (a[i - 1] if i else 1) * a[i] * (a[i + 1] if i + 1 < len(a) else 1)
                   for i in range(len(a)))

    rng = random.Random(312)
    for _ in range(60):
        a = [rng.randint(0, 9) for _ in range(rng.randint(1, 7))]
        assert s.maxCoins(list(a)) == brute(a)


def test_super_ugly_number():
    s = _sol("313-super-ugly-number", "super-ugly-number")
    assert s.nthSuperUglyNumber(12, [2, 7, 13, 19]) == 32
    assert s.nthSuperUglyNumber(1, [2, 3, 5]) == 1
    assert s.nthSuperUglyNumber(15, [3, 5, 7, 11, 19, 23, 29, 41, 43, 47]) == 35
    primes = [2, 3, 5]
    seen, k = [], 1
    while len(seen) < 50:
        m = k
        for p in primes:
            while m % p == 0:
                m //= p
        if m == 1:
            seen.append(k)
        k += 1
    assert [s.nthSuperUglyNumber(i, primes) for i in range(1, 51)] == seen


def test_count_smaller():
    s = _sol("315-count-of-smaller-numbers-after-self", "count-of-smaller-numbers-after-self")
    assert s.countSmaller([5, 2, 6, 1]) == [2, 1, 1, 0]
    assert s.countSmaller([-1]) == [0]
    assert s.countSmaller([-1, -1]) == [0, 0]
    rng = random.Random(315)
    for _ in range(100):
        a = [rng.randint(-10, 10) for _ in range(rng.randint(1, 20))]
        assert s.countSmaller(a) == [sum(y < x for y in a[i + 1:]) for i, x in enumerate(a)]
