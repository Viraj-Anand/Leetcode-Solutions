"""Tests for batch r84: 963, 965-971."""
import itertools
import random

from helpers import build_tree, load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py", class_name="Solution")


def test_963_examples():
    s = sol("963-minimum-area-rectangle-ii", "minimum-area-rectangle-ii")
    assert abs(s.minAreaFreeRect([[1, 2], [2, 1], [1, 0], [0, 1]]) - 2.0) < 1e-5
    assert abs(s.minAreaFreeRect([[0, 1], [2, 1], [1, 1], [1, 0], [2, 0]]) - 1.0) < 1e-5
    assert s.minAreaFreeRect([[0, 3], [1, 2], [3, 1], [1, 3], [2, 1]]) == 0
    assert s.minAreaFreeRect([[0, 0]]) == 0


def _brute_rect(pts):
    best = 0
    for a, b, c, d in itertools.permutations(pts, 4):
        # a-b-c-d in order: parallelogram with a right angle at b
        if (a[0] + c[0], a[1] + c[1]) != (b[0] + d[0], b[1] + d[1]):
            continue
        if (a[0] - b[0]) * (c[0] - b[0]) + (a[1] - b[1]) * (c[1] - b[1]) != 0:
            continue
        area = abs((a[0] - b[0]) * (c[1] - b[1]) - (a[1] - b[1]) * (c[0] - b[0]))
        if area and (best == 0 or area < best):
            best = area
    return best


def test_963_random():
    s = sol("963-minimum-area-rectangle-ii", "minimum-area-rectangle-ii")
    rng = random.Random(963)
    for _ in range(60):
        cells = [(x, y) for x in range(5) for y in range(5)]
        pts = [list(p) for p in rng.sample(cells, rng.randint(1, 8))]
        assert abs(s.minAreaFreeRect(pts) - _brute_rect(pts)) < 1e-5


def test_965_examples():
    s = sol("965-univalued-binary-tree", "univalued-binary-tree")
    assert s.isUnivalTree(build_tree([1, 1, 1, 1, 1, None, 1])) is True
    assert s.isUnivalTree(build_tree([2, 2, 2, 5, 2])) is False
    assert s.isUnivalTree(build_tree([7])) is True


def test_966_examples():
    s = sol("966-vowel-spellchecker", "vowel-spellchecker")
    wl = ["KiTe", "kite", "hare", "Hare"]
    q = ["kite", "Kite", "KiTe", "Hare", "HARE", "Hear", "hear", "keti", "keet", "keto"]
    assert s.spellchecker(wl, q) == ["kite", "KiTe", "KiTe", "Hare", "hare", "", "", "KiTe", "", "KiTe"]
    assert s.spellchecker(["yellow"], ["YellOw"]) == ["yellow"]


def test_966_random():
    s = sol("966-vowel-spellchecker", "vowel-spellchecker")
    rng = random.Random(966)

    def brute(wl, q):
        if q in wl:
            return q
        for w in wl:
            if w.lower() == q.lower():
                return w
        dv = lambda x: "".join("*" if c in "aeiou" else c for c in x.lower())
        for w in wl:
            if dv(w) == dv(q):
                return w
        return ""

    for _ in range(100):
        word = lambda: "".join(rng.choice("aAeEbB") for _ in range(rng.randint(1, 3)))
        wl = [word() for _ in range(rng.randint(1, 6))]
        qs = [word() for _ in range(6)]
        assert s.spellchecker(wl, qs) == [brute(wl, q) for q in qs]


def test_967_examples():
    s = sol("967-numbers-with-same-consecutive-differences", "numbers-with-same-consecutive-differences")
    assert sorted(s.numsSameConsecDiff(3, 7)) == [181, 292, 707, 818, 929]
    assert sorted(s.numsSameConsecDiff(2, 1)) == [10, 12, 21, 23, 32, 34, 43, 45, 54, 56, 65, 67, 76, 78, 87, 89, 98]
    assert sorted(s.numsSameConsecDiff(2, 0)) == [11, 22, 33, 44, 55, 66, 77, 88, 99]


def test_967_random():
    s = sol("967-numbers-with-same-consecutive-differences", "numbers-with-same-consecutive-differences")
    for n in range(2, 6):
        for k in range(10):
            exp = sorted(
                v for v in range(10 ** (n - 1), 10 ** n)
                if all(abs(int(a) - int(b)) == k for a, b in zip(str(v), str(v)[1:]))
            )
            got = s.numsSameConsecDiff(n, k)
            assert sorted(got) == exp and len(got) == len(set(got))


def test_968_examples():
    s = sol("968-binary-tree-cameras", "binary-tree-cameras")
    assert s.minCameraCover(build_tree([0, 0, None, 0, 0])) == 1
    assert s.minCameraCover(build_tree([0, 0, None, 0, None, 0, None, None, 0])) == 2
    assert s.minCameraCover(build_tree([0])) == 1


def test_968_random():
    s = sol("968-binary-tree-cameras", "binary-tree-cameras")
    rng = random.Random(968)

    def rand_tree(n):
        arr, open_slots = [0], 1
        # grow via level order with random gaps
        nodes = 1
        i = 0
        while nodes < n:
            if arr[i] is not None:
                for _ in range(2):
                    if nodes < n and rng.random() < 0.7:
                        arr.append(0)
                        nodes += 1
                    else:
                        arr.append(None)
            i += 1
            if i >= len(arr):
                break
        while arr and arr[-1] is None:
            arr.pop()
        return arr

    def brute(root):
        nodes = []
        parent = {}
        stack = [root]
        while stack:
            x = stack.pop()
            nodes.append(x)
            for c in (x.left, x.right):
                if c:
                    parent[c] = x
                    stack.append(c)
        for r in range(len(nodes) + 1):
            for combo in itertools.combinations(nodes, r):
                cov = set()
                for c in combo:
                    cov.add(c)
                    if c in parent:
                        cov.add(parent[c])
                    for ch in (c.left, c.right):
                        if ch:
                            cov.add(ch)
                if len(cov) == len(nodes):
                    return r

    for _ in range(60):
        arr = rand_tree(rng.randint(1, 10))
        assert s.minCameraCover(build_tree(arr)) == brute(build_tree(arr)), arr


def test_968_deep():
    s = sol("968-binary-tree-cameras", "binary-tree-cameras")
    arr = []
    for _ in range(3000):
        arr += [0, None]
    assert s.minCameraCover(build_tree(arr[:-1])) == 1000


def test_969_examples():
    s = sol("969-pancake-sorting", "pancake-sorting")
    assert s.pancakeSort([1, 2, 3]) == []


def _apply(arr, flips):
    arr = list(arr)
    for k in flips:
        arr[:k] = arr[:k][::-1]
    return arr


def test_969_random():
    s = sol("969-pancake-sorting", "pancake-sorting")
    rng = random.Random(969)
    for _ in range(100):
        n = rng.randint(1, 30)
        arr = list(range(1, n + 1))
        rng.shuffle(arr)
        orig = list(arr)
        flips = s.pancakeSort(arr)
        assert arr == orig
        assert all(1 <= k <= n for k in flips) and len(flips) <= 10 * n
        assert _apply(orig, flips) == sorted(orig)
    assert _apply([3, 2, 4, 1], s.pancakeSort([3, 2, 4, 1])) == [1, 2, 3, 4]


def test_970_examples():
    s = sol("970-powerful-integers", "powerful-integers")
    assert sorted(s.powerfulIntegers(2, 3, 10)) == [2, 3, 4, 5, 7, 9, 10]
    assert sorted(s.powerfulIntegers(3, 5, 15)) == [2, 4, 6, 8, 10, 14]
    assert s.powerfulIntegers(1, 1, 1) == []
    assert s.powerfulIntegers(1, 1, 2) == [2]
    assert s.powerfulIntegers(2, 1, 0) == []


def test_970_random():
    s = sol("970-powerful-integers", "powerful-integers")
    rng = random.Random(970)
    for _ in range(100):
        x, y, b = rng.randint(1, 6), rng.randint(1, 6), rng.randint(0, 200)
        exp = sorted({x ** i + y ** j for i in range(9) for j in range(9) if x ** i + y ** j <= b})
        got = s.powerfulIntegers(x, y, b)
        assert sorted(got) == exp and len(got) == len(set(got))


def test_971_examples():
    s = sol("971-flip-binary-tree-to-match-preorder-traversal", "flip-binary-tree-to-match-preorder-traversal")
    assert s.flipMatchVoyage(build_tree([1, 2]), [2, 1]) == [-1]
    assert s.flipMatchVoyage(build_tree([1, 2, 3]), [1, 3, 2]) == [1]
    assert s.flipMatchVoyage(build_tree([1, 2, 3]), [1, 2, 3]) == []
    assert s.flipMatchVoyage(build_tree([1]), [1]) == []


def test_971_random():
    s = sol("971-flip-binary-tree-to-match-preorder-traversal", "flip-binary-tree-to-match-preorder-traversal")
    rng = random.Random(971)

    def gen(vals):
        if not vals:
            return None
        v = vals[0]
        rest = vals[1:]
        k = rng.randint(0, len(rest))
        return [v, gen(rest[:k]), gen(rest[k:])]

    def pre(t, flips, flip_set):
        if t is None:
            return
        out.append(t[0])
        l, r = t[1], t[2]
        if t[0] in flip_set:
            l, r = r, l
        pre(l, flips, flip_set)
        pre(r, flips, flip_set)

    def to_arr(t):
        res, q = [], [t]
        while q:
            x = q.pop(0)
            if x is None:
                res.append(None)
            else:
                res.append(x[0])
                q += [x[1], x[2]]
        while res and res[-1] is None:
            res.pop()
        return res

    global out
    for _ in range(80):
        n = rng.randint(1, 7)
        tree = gen(list(range(1, n + 1)))
        arr = to_arr(tree)
        # choose a random flip subset to build a target voyage (always feasible)
        flip_set = {v for v in range(1, n + 1) if rng.random() < 0.5}
        out = []
        pre(tree, None, flip_set)
        voyage = list(out)
        got = s.flipMatchVoyage(build_tree(arr), voyage)
        assert got != [-1]
        # applying the returned flips must reproduce the voyage
        out = []
        pre(tree, None, set(got))
        assert out == voyage
        assert len(got) <= len(flip_set)
        # a shuffled voyage is checked against brute force over all flip subsets
        bad = list(voyage)
        rng.shuffle(bad)
        feasible = False
        for r in range(n + 1):
            for combo in itertools.combinations(range(1, n + 1), r):
                out = []
                pre(tree, None, set(combo))
                if out == bad:
                    feasible = True
        res = s.flipMatchVoyage(build_tree(arr), bad)
        assert (res != [-1]) == feasible
