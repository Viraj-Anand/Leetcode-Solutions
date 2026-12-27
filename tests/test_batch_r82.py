"""Tests for batch r82: 947, 948, 949, 950, 951, 952, 953, 954."""
import itertools
import random
from collections import Counter, deque
from math import gcd

from helpers import build_tree, load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py", class_name="Solution")


# ---- 947 ----
def _stones_ref(stones):
    n = len(stones)
    seen = [False] * n
    comps = 0
    for i in range(n):
        if seen[i]:
            continue
        comps += 1
        stack = [i]
        seen[i] = True
        while stack:
            u = stack.pop()
            for v in range(n):
                if not seen[v] and (stones[u][0] == stones[v][0] or stones[u][1] == stones[v][1]):
                    seen[v] = True
                    stack.append(v)
    return n - comps


def test_947_examples():
    s = sol("947-most-stones-removed-with-same-row-or-column", "most-stones-removed-with-same-row-or-column")
    assert s.removeStones([[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]) == 5
    assert s.removeStones([[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]) == 3
    assert s.removeStones([[0, 0]]) == 0


def test_947_random():
    s = sol("947-most-stones-removed-with-same-row-or-column", "most-stones-removed-with-same-row-or-column")
    rng = random.Random(947)
    for _ in range(200):
        pts = list({(rng.randint(0, 5), rng.randint(0, 5)) for _ in range(rng.randint(1, 12))})
        st = [list(p) for p in pts]
        assert s.removeStones(st) == _stones_ref(st)


# ---- 948 ----
def _tokens_ref(tokens, power):
    best = 0
    n = len(tokens)

    def go(mask, p, sc):
        nonlocal best
        best = max(best, sc)
        for i in range(n):
            if mask >> i & 1:
                continue
            if p >= tokens[i]:
                go(mask | 1 << i, p - tokens[i], sc + 1)
            if sc >= 1:
                go(mask | 1 << i, p + tokens[i], sc - 1)

    go(0, power, 0)
    return best


def test_948_examples():
    s = sol("948-bag-of-tokens", "bag-of-tokens")
    assert s.bagOfTokensScore([100], 50) == 0
    assert s.bagOfTokensScore([200, 100], 150) == 1
    assert s.bagOfTokensScore([100, 200, 300, 400], 200) == 2
    assert s.bagOfTokensScore([], 10) == 0


def test_948_random():
    s = sol("948-bag-of-tokens", "bag-of-tokens")
    rng = random.Random(948)
    for _ in range(200):
        t = [rng.randint(0, 10) for _ in range(rng.randint(0, 6))]
        p = rng.randint(0, 12)
        assert s.bagOfTokensScore(list(t), p) == _tokens_ref(t, p)


# ---- 949 ----
def test_949():
    s = sol("949-largest-time-for-given-digits", "largest-time-for-given-digits")
    assert s.largestTimeFromDigits([1, 2, 3, 4]) == "23:41"
    assert s.largestTimeFromDigits([5, 5, 5, 5]) == ""
    assert s.largestTimeFromDigits([0, 0, 0, 0]) == "00:00"
    rng = random.Random(949)
    for _ in range(300):
        arr = [rng.randint(0, 9) for _ in range(4)]
        exp = ""
        for p in itertools.permutations(arr):
            h, m = p[0] * 10 + p[1], p[2] * 10 + p[3]
            if h < 24 and m < 60:
                t = f"{h:02d}:{m:02d}"
                exp = max(exp, t)
        assert s.largestTimeFromDigits(arr) == exp


# ---- 950 ----
def _reveal(order):
    q = deque(order)
    out = []
    while q:
        out.append(q.popleft())
        if q:
            q.append(q.popleft())
    return out


def test_950():
    s = sol("950-reveal-cards-in-increasing-order", "reveal-cards-in-increasing-order")
    assert s.deckRevealedIncreasing([17, 13, 11, 2, 3, 5, 7]) == [2, 13, 3, 11, 5, 17, 7]
    assert s.deckRevealedIncreasing([1, 1000]) == [1, 1000]
    assert s.deckRevealedIncreasing([5]) == [5]
    rng = random.Random(950)
    for _ in range(100):
        d = rng.sample(range(1, 100), rng.randint(1, 15))
        res = s.deckRevealedIncreasing(list(d))
        assert _reveal(res) == sorted(d)


# ---- 951 ----
def _flip_ref(a, b):
    if a is None or b is None:
        return a is b
    if a.val != b.val:
        return False
    return (_flip_ref(a.left, b.left) and _flip_ref(a.right, b.right)) or (
        _flip_ref(a.left, b.right) and _flip_ref(a.right, b.left))


def test_951_examples():
    s = sol("951-flip-equivalent-binary-trees", "flip-equivalent-binary-trees")
    a = build_tree([1, 2, 3, 4, 5, 6, None, None, None, 7, 8])
    b = build_tree([1, 3, 2, None, 6, 4, 5, None, None, None, None, 8, 7])
    assert s.flipEquiv(a, b) is True
    assert s.flipEquiv(None, None) is True
    assert s.flipEquiv(None, build_tree([1])) is False
    assert s.flipEquiv(build_tree([1, 2]), build_tree([1, None, 3])) is False


def test_951_random():
    s = sol("951-flip-equivalent-binary-trees", "flip-equivalent-binary-trees")
    rng = random.Random(951)

    def gen(depth):
        if depth == 0 or rng.random() < 0.25:
            return None
        node = {"v": rng.randint(1, 3), "l": gen(depth - 1), "r": gen(depth - 1)}
        return node

    def mk(d, flip):
        if d is None:
            return None
        from helpers import TreeNode
        n = TreeNode(d["v"])
        l, r = mk(d["l"], flip), mk(d["r"], flip)
        if flip and rng.random() < 0.5:
            l, r = r, l
        n.left, n.right = l, r
        return n

    for _ in range(200):
        d1, d2 = gen(4), gen(4)
        assert s.flipEquiv(mk(d1, False), mk(d2, False)) == _flip_ref(mk(d1, False), mk(d2, False))
        assert s.flipEquiv(mk(d1, False), mk(d1, True)) is True


# ---- 952 ----
def _comp_ref(nums):
    n = len(nums)
    par = list(range(n))

    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for i in range(n):
        for j in range(i + 1, n):
            if gcd(nums[i], nums[j]) > 1:
                par[f(i)] = f(j)
    return max(Counter(f(i) for i in range(n)).values())


def test_952():
    s = sol("952-largest-component-size-by-common-factor", "largest-component-size-by-common-factor")
    assert s.largestComponentSize([4, 6, 15, 35]) == 4
    assert s.largestComponentSize([20, 50, 9, 63]) == 2
    assert s.largestComponentSize([2, 3, 6, 7, 4, 12, 21, 39]) == 8
    assert s.largestComponentSize([1]) == 1
    rng = random.Random(952)
    for _ in range(150):
        nums = rng.sample(range(1, 200), rng.randint(1, 12))
        assert s.largestComponentSize(list(nums)) == _comp_ref(nums)


# ---- 953 ----
def test_953():
    s = sol("953-verifying-an-alien-dictionary", "verifying-an-alien-dictionary")
    abc = "abcdefghijklmnopqrstuvwxyz"
    assert s.isAlienSorted(["hello", "leetcode"], "hlabcdefgijkmnopqrstuvwxyz") is True
    assert s.isAlienSorted(["word", "world", "row"], "worldabcefghijkmnpqstuvxyz") is False
    assert s.isAlienSorted(["apple", "app"], abc) is False
    assert s.isAlienSorted(["app", "apple"], abc) is True
    rng = random.Random(953)
    for _ in range(200):
        order = list(abc)
        rng.shuffle(order)
        order = "".join(order)
        words = ["".join(rng.choice("abc") for _ in range(rng.randint(1, 4))) for _ in range(rng.randint(1, 5))]
        tr = str.maketrans(order, abc)
        exp = [w.translate(tr) for w in words]
        assert s.isAlienSorted(words, order) == (exp == sorted(exp))


# ---- 954 ----
def _doubled_ref(arr):
    n = len(arr)
    for p in set(itertools.permutations(arr)):
        if all(p[2 * i + 1] == 2 * p[2 * i] for i in range(n // 2)):
            return True
    return False


def test_954():
    s = sol("954-array-of-doubled-pairs", "array-of-doubled-pairs")
    assert s.canReorderDoubled([3, 1, 3, 6]) is False
    assert s.canReorderDoubled([2, 1, 2, 6]) is False
    assert s.canReorderDoubled([4, -2, 2, -4]) is True
    assert s.canReorderDoubled([0, 0]) is True
    assert s.canReorderDoubled([0]  * 2 + [1, 2]) is True
    rng = random.Random(954)
    for _ in range(300):
        n = rng.choice([2, 4, 6])
        arr = [rng.randint(-4, 4) for _ in range(n)]
        assert s.canReorderDoubled(list(arr)) == _doubled_ref(arr)
