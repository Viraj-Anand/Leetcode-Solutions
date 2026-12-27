"""Tests for batch r80: 931, 932, 933, 934, 935, 936, 937, 938."""
import random
from collections import deque

from helpers import build_tree, load_solution


def sol(folder, slug, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", class_name=class_name)


# ---- 931 ----
def brute_fall(m):
    n = len(m)

    def go(r, c):
        if c < 0 or c >= n:
            return float("inf")
        if r == n - 1:
            return m[r][c]
        return m[r][c] + min(go(r + 1, c + d) for d in (-1, 0, 1))

    return min(go(0, c) for c in range(n))


def test_931():
    s = sol("931-minimum-falling-path-sum", "minimum-falling-path-sum")
    assert s.minFallingPathSum([[2, 1, 3], [6, 5, 4], [7, 8, 9]]) == 13
    assert s.minFallingPathSum([[-19, 57], [-40, -5]]) == -59
    assert s.minFallingPathSum([[5]]) == 5
    rnd = random.Random(1)
    for _ in range(100):
        n = rnd.randint(1, 5)
        m = [[rnd.randint(-9, 9) for _ in range(n)] for _ in range(n)]
        assert s.minFallingPathSum(m) == brute_fall(m)


# ---- 932 ----
def is_beautiful(a, n):
    if sorted(a) != list(range(1, n + 1)):
        return False
    pos = {v: i for i, v in enumerate(a)}
    for i in range(n):
        for j in range(i + 1, n):
            tot = a[i] + a[j]
            if tot % 2 == 0 and i < pos[tot // 2] < j:
                return False
    return True


def test_932():
    s = sol("932-beautiful-array", "beautiful-array")
    for n in list(range(1, 40)) + [100, 255, 256, 257]:
        assert is_beautiful(s.beautifulArray(n), n)


# ---- 933 ----
def test_933():
    c = load_solution("933-number-of-recent-calls/number-of-recent-calls.py", class_name="RecentCounter")
    assert [c.ping(t) for t in (1, 100, 3001, 3002)] == [1, 2, 3, 3]
    c = load_solution("933-number-of-recent-calls/number-of-recent-calls.py", class_name="RecentCounter")
    rnd = random.Random(2)
    t, seen = 0, []
    for _ in range(200):
        t += rnd.randint(1, 1500)
        seen.append(t)
        assert c.ping(t) == sum(1 for x in seen if x >= t - 3000)


# ---- 934 ----
def brute_bridge(g):
    n = len(g)
    cells = [(r, c) for r in range(n) for c in range(n) if g[r][c]]
    comp = {}
    k = 0
    for cell in cells:
        if cell in comp:
            continue
        k += 1
        comp[cell] = k
        st = [cell]
        while st:
            r, c = st.pop()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nb = (r + dr, c + dc)
                if nb in set(cells) and nb not in comp:
                    comp[nb] = k
                    st.append(nb)
    a = [x for x in cells if comp[x] == 1]
    b = [x for x in cells if comp[x] == 2]
    return min(abs(x[0] - y[0]) + abs(x[1] - y[1]) for x in a for y in b) - 1


def test_934():
    s = sol("934-shortest-bridge", "shortest-bridge")
    assert s.shortestBridge([[0, 1], [1, 0]]) == 1
    assert s.shortestBridge([[0, 1, 0], [0, 0, 0], [0, 0, 1]]) == 2
    assert s.shortestBridge([[1, 1, 1, 1, 1], [1, 0, 0, 0, 1], [1, 0, 1, 0, 1], [1, 0, 0, 0, 1], [1, 1, 1, 1, 1]]) == 1
    rnd = random.Random(3)
    done = 0
    while done < 60:
        n = rnd.randint(2, 6)
        g = [[1 if rnd.random() < 0.3 else 0 for _ in range(n)] for _ in range(n)]
        cells = {(r, c) for r in range(n) for c in range(n) if g[r][c]}
        seen, comps = set(), 0
        for cell in cells:
            if cell in seen:
                continue
            comps += 1
            q = deque([cell])
            seen.add(cell)
            while q:
                r, c = q.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nb = (r + dr, c + dc)
                    if nb in cells and nb not in seen:
                        seen.add(nb)
                        q.append(nb)
        if comps != 2:
            continue
        done += 1
        assert s.shortestBridge([row[:] for row in g]) == brute_bridge(g)


# ---- 935 ----
def test_935():
    s = sol("935-knight-dialer", "knight-dialer")
    assert s.knightDialer(1) == 10
    assert s.knightDialer(2) == 20
    assert s.knightDialer(3131) == 136006598
    pad = {(r, c): d for d, (r, c) in enumerate([(3, 1), (0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)])}
    cells = list(pad)

    def brute(n):
        def go(p, k):
            if k == 1:
                return 1
            return sum(go(q, k - 1) for q in cells
                       if sorted((abs(p[0] - q[0]), abs(p[1] - q[1]))) == [1, 2])
        return sum(go(p, n) for p in cells)

    for n in range(1, 8):
        assert s.knightDialer(n) == brute(n) % (10**9 + 7)


# ---- 936 ----
def apply_stamps(stamp, target, seq):
    s = ["?"] * len(target)
    for i in seq:
        assert 0 <= i <= len(target) - len(stamp)
        s[i:i + len(stamp)] = list(stamp)
    return "".join(s)


def test_936():
    s = sol("936-stamping-the-sequence", "stamping-the-sequence")
    for stamp, target in [("abc", "ababc"), ("abca", "aabcaca"), ("a", "aaa"), ("ab", "ba")]:
        seq = s.movesToStamp(stamp, target)
        if stamp == "ab" and target == "ba":
            assert seq == []
            continue
        assert len(seq) <= 10 * len(target)
        assert apply_stamps(stamp, target, seq) == target
    # random: build targets by stamping so they are always reachable
    rnd = random.Random(4)
    for _ in range(150):
        m = rnd.randint(1, 4)
        n = rnd.randint(m, 10)
        stamp = "".join(rnd.choice("ab") for _ in range(m))
        t = ["?"] * n
        for _ in range(rnd.randint(1, 8)):
            i = rnd.randint(0, n - m)
            t[i:i + m] = list(stamp)
        if "?" in t:
            continue
        target = "".join(t)
        seq = s.movesToStamp(stamp, target)
        assert seq and len(seq) <= 10 * n
        assert apply_stamps(stamp, target, seq) == target


# ---- 937 ----
def ref_reorder(logs):
    letters = [l for l in logs if not l.split(" ", 1)[1][0].isdigit()]
    digits = [l for l in logs if l.split(" ", 1)[1][0].isdigit()]
    letters.sort(key=lambda l: (l.split(" ", 1)[1], l.split(" ", 1)[0]))
    return letters + digits


def test_937():
    s = sol("937-reorder-data-in-log-files", "reorder-data-in-log-files")
    assert s.reorderLogFiles(["dig1 8 1 5 1", "let1 art can", "dig2 3 6", "let2 own kit dig", "let3 art zero"]) == \
        ["let1 art can", "let3 art zero", "let2 own kit dig", "dig1 8 1 5 1", "dig2 3 6"]
    assert s.reorderLogFiles(["a1 9 2 3 1", "g1 act car", "zo4 4 7", "ab1 off key dog", "a8 act zoo"]) == \
        ["g1 act car", "a8 act zoo", "ab1 off key dog", "a1 9 2 3 1", "zo4 4 7"]
    rnd = random.Random(5)
    for _ in range(100):
        logs = []
        for i in range(rnd.randint(1, 10)):
            if rnd.random() < 0.5:
                body = " ".join(str(rnd.randint(0, 9)) for _ in range(rnd.randint(1, 3)))
            else:
                body = " ".join(rnd.choice(["a", "b", "ab"]) for _ in range(rnd.randint(1, 3)))
            logs.append(f"id{rnd.randint(0, 5)}x{i} {body}")
        assert s.reorderLogFiles(logs) == ref_reorder(logs)


# ---- 938 ----
def test_938():
    s = sol("938-range-sum-of-bst", "range-sum-of-bst")
    assert s.rangeSumBST(build_tree([10, 5, 15, 3, 7, None, 18]), 7, 15) == 32
    assert s.rangeSumBST(build_tree([10, 5, 15, 3, 7, 13, 18, 1, None, 6]), 6, 10) == 23
    rnd = random.Random(6)
    for _ in range(80):
        vals = rnd.sample(range(1, 60), rnd.randint(1, 15))
        # build a BST by insertion and serialise level order
        nodes = {}

        def insert(root, v):
            if root is None:
                return [v, None, None]
            side = 1 if v < root[0] else 2
            root[side] = insert(root[side], v)
            return root

        root = None
        for v in vals:
            root = insert(root, v)
        out, q = [], deque([root])
        while q:
            x = q.popleft()
            if x is None:
                out.append(None)
                continue
            out.append(x[0])
            q.append(x[1])
            q.append(x[2])
        while out and out[-1] is None:
            out.pop()
        lo, hi = sorted((rnd.randint(1, 60), rnd.randint(1, 60)))
        assert s.rangeSumBST(build_tree(out), lo, hi) == sum(v for v in vals if lo <= v <= hi)
