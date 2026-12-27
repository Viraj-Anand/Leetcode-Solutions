import random
from collections import deque
from itertools import combinations

from helpers import build_tree, load_solution


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


def _is_subseq(s, t):
    it = iter(t)
    return all(c in it for c in s)


def _subseqs(s):
    out = set()
    for mask in range(1 << len(s)):
        out.add("".join(s[i] for i in range(len(s)) if mask >> i & 1))
    return out


def test_522_lus_ii():
    sol = _sol("522-longest-uncommon-subsequence-ii", "longest-uncommon-subsequence-ii")
    assert sol.findLUSlength(["aba", "cdc", "eae"]) == 3
    assert sol.findLUSlength(["aaa", "aaa", "aa"]) == -1
    rng = random.Random(522)
    for _ in range(150):
        strs = ["".join(rng.choice("ab") for _ in range(rng.randint(1, 5))) for _ in range(rng.randint(2, 5))]
        best = -1
        for i, s in enumerate(strs):
            for sub in _subseqs(s):
                if all(j == i or not _is_subseq(sub, t) for j, t in enumerate(strs)):
                    best = max(best, len(sub))
        assert sol.findLUSlength(list(strs)) == best, strs


def _reveal(board, click):
    b = [r[:] for r in board]
    m, n = len(b), len(b[0])
    r, c = click
    if b[r][c] == "M":
        b[r][c] = "X"
        return b

    def cnt(x, y):
        return sum(b[x + dx][y + dy] == "M" for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                   if (dx or dy) and 0 <= x + dx < m and 0 <= y + dy < n)

    def go(x, y):
        if not (0 <= x < m and 0 <= y < n) or b[x][y] != "E":
            return
        k = cnt(x, y)
        if k:
            b[x][y] = str(k)
            return
        b[x][y] = "B"
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                go(x + dx, y + dy)

    go(r, c)
    return b


def test_529_minesweeper():
    sol = _sol("529-minesweeper", "minesweeper")
    b = [["E", "E", "E", "E", "E"], ["E", "E", "M", "E", "E"], ["E", "E", "E", "E", "E"], ["E", "E", "E", "E", "E"]]
    assert sol.updateBoard([r[:] for r in b], [3, 0]) == [
        ["B", "1", "E", "1", "B"], ["B", "1", "M", "1", "B"], ["B", "1", "1", "1", "B"], ["B", "B", "B", "B", "B"]]
    assert sol.updateBoard([r[:] for r in b], [1, 2])[1][2] == "X"
    rng = random.Random(529)
    for _ in range(100):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        g = [[rng.choice("EEEM") for _ in range(n)] for _ in range(m)]
        click = [rng.randrange(m), rng.randrange(n)]
        assert sol.updateBoard([r[:] for r in g], click) == _reveal(g, click)


def test_535_codec():
    codec = _sol("535-encode-and-decode-tinyurl", "encode-and-decode-tinyurl", class_name="Codec")
    urls = ["https://leetcode.com/problems/design-tinyurl", "http://a.b/c?d=e", "https://x.y"]
    shorts = [codec.encode(u) for u in urls]
    assert len(set(shorts)) == len(urls)
    for u, s in zip(urls, shorts):
        assert s.startswith("http://tinyurl.com/")
        assert codec.decode(s) == u
        assert codec.encode(u) == s


def test_537_complex_multiply():
    sol = _sol("537-complex-number-multiplication", "complex-number-multiplication")
    assert sol.complexNumberMultiply("1+1i", "1+1i") == "0+2i"
    assert sol.complexNumberMultiply("1+-1i", "1+-1i") == "0+-2i"
    rng = random.Random(537)
    for _ in range(200):
        a, b, c, d = (rng.randint(-100, 100) for _ in range(4))
        z = complex(a, b) * complex(c, d)
        assert sol.complexNumberMultiply(f"{a}+{b}i", f"{c}+{d}i") == f"{int(z.real)}+{int(z.imag)}i"


def _vals(t):
    if t is None:
        return []
    return _vals(t.left) + [t.val] + _vals(t.right)


def test_538_convert_bst():
    sol = _sol("538-convert-bst-to-greater-tree", "convert-bst-to-greater-tree")
    root = build_tree([4, 1, 6, 0, 2, 5, 7, None, None, None, 3, None, None, None, 8])
    assert _vals(sol.convertBST(root)) == [36, 36, 35, 33, 30, 26, 21, 15, 8]
    assert sol.convertBST(None) is None
    one = sol.convertBST(build_tree([0, None, 1]))
    assert _vals(one) == [1, 1]


def test_539_min_time_diff():
    sol = _sol("539-minimum-time-difference", "minimum-time-difference")
    assert sol.findMinDifference(["23:59", "00:00"]) == 1
    assert sol.findMinDifference(["00:00", "23:59", "00:00"]) == 0
    rng = random.Random(539)
    for _ in range(200):
        ms = [rng.randrange(1440) for _ in range(rng.randint(2, 8))]
        ts = [f"{m // 60:02d}:{m % 60:02d}" for m in ms]
        want = min(min(abs(a - b), 1440 - abs(a - b)) for a, b in combinations(ms, 2))
        assert sol.findMinDifference(ts) == want
    assert sol.findMinDifference([f"{m // 60:02d}:{m % 60:02d}" for m in range(1440)] + ["00:00"]) == 0


def test_540_single_element():
    sol = _sol("540-single-element-in-a-sorted-array", "single-element-in-a-sorted-array")
    assert sol.singleNonDuplicate([1, 1, 2, 3, 3, 4, 4, 8, 8]) == 2
    assert sol.singleNonDuplicate([3, 3, 7, 7, 10, 11, 11]) == 10
    assert sol.singleNonDuplicate([5]) == 5
    rng = random.Random(540)
    for _ in range(200):
        vals = sorted(rng.sample(range(100), rng.randint(1, 15)))
        single = rng.choice(vals)
        arr = sorted([v for v in vals if v != single] * 2 + [single])
        assert sol.singleNonDuplicate(arr) == single


def test_542_01_matrix():
    sol = _sol("542-01-matrix", "01-matrix")
    assert sol.updateMatrix([[0, 0, 0], [0, 1, 0], [1, 1, 1]]) == [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
    rng = random.Random(542)
    for _ in range(100):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        g = [[rng.choice([0, 1, 1]) for _ in range(n)] for _ in range(m)]
        g[rng.randrange(m)][rng.randrange(n)] = 0
        zeros = [(i, j) for i in range(m) for j in range(n) if g[i][j] == 0]
        want = [[min(abs(i - a) + abs(j - b) for a, b in zeros) for j in range(n)] for i in range(m)]
        assert sol.updateMatrix([r[:] for r in g]) == want
