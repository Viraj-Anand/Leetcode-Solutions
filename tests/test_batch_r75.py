"""Tests for batch r75: 803, 888, 889, 890, 891, 892, 893, 894."""
import random
from itertools import combinations, permutations

from helpers import build_tree, load_solution, tree_to_list


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


# ---------- 803 Bricks Falling When Hit ----------
def _stable_count(g):
    m, n = len(g), len(g[0])
    seen = set()
    stack = [(0, c) for c in range(n) if g[0][c] == 1]
    seen.update(stack)
    while stack:
        r, c = stack.pop()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and g[nr][nc] == 1 and (nr, nc) not in seen:
                seen.add((nr, nc))
                stack.append((nr, nc))
    return seen


def _hit_brute(grid, hits):
    g = [row[:] for row in grid]
    res = []
    for r, c in hits:
        if g[r][c] == 0:
            res.append(0)
            continue
        g[r][c] = 0
        stable = _stable_count(g)
        fallen = 0
        for i in range(len(g)):
            for j in range(len(g[0])):
                if g[i][j] == 1 and (i, j) not in stable:
                    g[i][j] = 0
                    fallen += 1
        res.append(fallen)
    return res


def test_803_bricks_falling_when_hit():
    s = sol("803-bricks-falling-when-hit", "bricks-falling-when-hit")
    assert s.hitBricks([[1, 0, 0, 0], [1, 1, 1, 0]], [[1, 0]]) == [2]
    assert s.hitBricks([[1, 0, 0, 0], [1, 1, 0, 0]], [[1, 1], [1, 0]]) == [0, 0]
    rng = random.Random(803)
    for _ in range(200):
        m, n = rng.randint(1, 5), rng.randint(1, 5)
        grid = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        stable = _stable_count(grid)  # problem guarantees an initially stable grid
        grid = [[1 if (r, c) in stable else 0 for c in range(n)] for r in range(m)]
        cells = [(r, c) for r in range(m) for c in range(n)]
        hits = [list(x) for x in rng.sample(cells, rng.randint(1, len(cells)))]
        assert s.hitBricks(grid, hits) == _hit_brute(grid, hits)


# ---------- 888 Fair Candy Swap ----------
def test_888_fair_candy_swap():
    s = sol("888-fair-candy-swap", "fair-candy-swap")
    assert s.fairCandySwap([1, 1], [2, 2]) == [1, 2]
    assert s.fairCandySwap([1, 2], [2, 3]) == [1, 2]
    assert s.fairCandySwap([2], [1, 3]) == [2, 3]
    rng = random.Random(888)
    for _ in range(100):
        a = [rng.randint(1, 10) for _ in range(rng.randint(1, 6))]
        b = [rng.randint(1, 10) for _ in range(rng.randint(1, 6))]
        if (sum(a) + sum(b)) % 2:
            continue
        valid = [(x, y) for x in a for y in b if sum(a) - x + y == sum(b) - y + x]
        if not valid:
            continue
        x, y = s.fairCandySwap(a, b)
        assert (x, y) in valid


# ---------- 889 Construct Binary Tree from Preorder and Postorder ----------
def _pre(t):
    return [] if not t else [t.val] + _pre(t.left) + _pre(t.right)


def _post(t):
    return [] if not t else _post(t.left) + _post(t.right) + [t.val]


def test_889_construct_from_pre_post():
    s = sol("889-construct-binary-tree-from-preorder-and-postorder-traversal",
            "construct-binary-tree-from-preorder-and-postorder-traversal")
    t = s.constructFromPrePost([1, 2, 4, 5, 3, 6, 7], [4, 5, 2, 6, 7, 3, 1])
    assert tree_to_list(t) == [1, 2, 3, 4, 5, 6, 7]
    assert tree_to_list(s.constructFromPrePost([1], [1])) == [1]
    # full trees are unique; random shapes with unique values (full: 0 or 2 children)

    def rand_full(rng, k, it):
        if k == 1:
            return build_tree([next(it)])
        left = rng.randrange(1, k - 1, 2)
        root = build_tree([next(it)])
        root.left = rand_full(rng, left, it)
        root.right = rand_full(rng, k - 1 - left, it)
        return root

    rng = random.Random(889)
    for _ in range(100):
        k = rng.choice([1, 3, 5, 7, 9, 11, 15])
        vals = list(range(1, k + 1))
        rng.shuffle(vals)
        orig = rand_full(rng, k, iter(vals))
        got = s.constructFromPrePost(_pre(orig), _post(orig))
        assert tree_to_list(got) == tree_to_list(orig)
    # single-child shapes: any valid answer must reproduce both traversals
    t = build_tree([1, 2, None, 3])
    got = s.constructFromPrePost(_pre(t), _post(t))
    assert _pre(got) == _pre(t) and _post(got) == _post(t)


# ---------- 890 Find and Replace Pattern ----------
def test_890_find_and_replace_pattern():
    s = sol("890-find-and-replace-pattern", "find-and-replace-pattern")
    assert sorted(s.findAndReplacePattern(["abc", "deq", "mee", "aqq", "dkd", "ccc"], "abb")) == ["aqq", "mee"]
    assert s.findAndReplacePattern(["a", "b", "c"], "a") == ["a", "b", "c"]
    assert s.findAndReplacePattern(["abc"], "aab") == []
    assert s.findAndReplacePattern(["aab"], "abc") == []  # injectivity both ways


# ---------- 891 Sum of Subsequence Widths ----------
def test_891_sum_of_subsequence_widths():
    s = sol("891-sum-of-subsequence-widths", "sum-of-subsequence-widths")
    assert s.sumSubseqWidths([2, 1, 3]) == 6
    assert s.sumSubseqWidths([2]) == 0
    rng = random.Random(891)
    for _ in range(100):
        a = [rng.randint(1, 20) for _ in range(rng.randint(1, 9))]
        brute = sum(max(c) - min(c) for k in range(1, len(a) + 1) for c in combinations(a, k))
        assert s.sumSubseqWidths(a) == brute % (10**9 + 7)
    big = s.sumSubseqWidths(list(range(1, 100001)))
    assert 0 <= big < 10**9 + 7


# ---------- 892 Surface Area of 3D Shapes ----------
def _area_brute(grid):
    n = len(grid)
    cubes = {(i, j, k) for i in range(n) for j in range(n) for k in range(grid[i][j])}
    area = 0
    for x, y, z in cubes:
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            if (x + d[0], y + d[1], z + d[2]) not in cubes:
                area += 1
    return area


def test_892_surface_area():
    s = sol("892-surface-area-of-3d-shapes", "surface-area-of-3d-shapes")
    assert s.surfaceArea([[1, 2], [3, 4]]) == 34
    assert s.surfaceArea([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 32
    assert s.surfaceArea([[2, 2, 2], [2, 1, 2], [2, 2, 2]]) == 46
    assert s.surfaceArea([[0]]) == 0
    rng = random.Random(892)
    for _ in range(100):
        n = rng.randint(1, 5)
        g = [[rng.randint(0, 4) for _ in range(n)] for _ in range(n)]
        assert s.surfaceArea(g) == _area_brute(g)


# ---------- 893 Groups of Special-Equivalent Strings ----------
def _special_brute(words):
    def canon(w):
        best = set()
        for pe in permutations(w[0::2]):
            for po in permutations(w[1::2]):
                chars = [""] * len(w)
                chars[0::2] = pe
                chars[1::2] = po
                best.add("".join(chars))
        return frozenset(best)

    return len({canon(w) for w in words})


def test_893_groups_of_special_equivalent_strings():
    s = sol("893-groups-of-special-equivalent-strings", "groups-of-special-equivalent-strings")
    assert s.numSpecialEquivGroups(["abcd", "cdab", "cbad", "xyzz", "zzxy", "zzyx"]) == 3
    assert s.numSpecialEquivGroups(["abc", "acb", "bac", "bca", "cab", "cba"]) == 3
    rng = random.Random(893)
    for _ in range(100):
        ln = rng.randint(1, 6)
        words = ["".join(rng.choice("abc") for _ in range(ln)) for _ in range(rng.randint(1, 8))]
        assert s.numSpecialEquivGroups(words) == _special_brute(words)


# ---------- 894 All Possible Full Binary Trees ----------
def test_894_all_possible_full_binary_trees():
    s = sol("894-all-possible-full-binary-trees", "all-possible-full-binary-trees")
    assert s.allPossibleFBT(2) == []
    assert s.allPossibleFBT(4) == []
    assert [tree_to_list(t) for t in s.allPossibleFBT(1)] == [[0]]
    assert [tree_to_list(t) for t in s.allPossibleFBT(3)] == [[0, 0, 0]]
    seven = {tuple(tree_to_list(t)) for t in s.allPossibleFBT(7)}
    assert seven == {
        (0, 0, 0, None, None, 0, 0, None, None, 0, 0),
        (0, 0, 0, None, None, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, None, None, None, None, 0, 0),
        (0, 0, 0, 0, 0, None, None, 0, 0),
    }
    catalan = [1, 1, 2, 5, 14, 42, 132]
    for k in range(7):
        trees = s.allPossibleFBT(2 * k + 1)
        assert len(trees) == catalan[k]
        assert len({tuple(tree_to_list(t)) for t in trees}) == catalan[k]
