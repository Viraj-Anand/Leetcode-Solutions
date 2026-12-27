"""Tests for batch r62: 769, 771, 778, 779, 780, 781, 783, 785."""
import heapq
import random
from collections import Counter, deque
from itertools import permutations

from helpers import build_tree, load_solution


def sol(folder, slug, *args, cls="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=cls)


def test_769_max_chunks_to_make_sorted():
    s = sol("769-max-chunks-to-make-sorted", "max-chunks-to-make-sorted")
    assert s.maxChunksToSorted([4, 3, 2, 1, 0]) == 1
    assert s.maxChunksToSorted([1, 0, 2, 3, 4]) == 4
    assert s.maxChunksToSorted([0]) == 1
    for n in range(1, 7):
        for p in permutations(range(n)):
            # brute force: cut after i iff prefix is exactly {0..i}
            expected = sum(1 for i in range(n) if sorted(p[: i + 1]) == list(range(i + 1)))
            assert s.maxChunksToSorted(list(p)) == expected


def test_771_jewels_and_stones():
    s = sol("771-jewels-and-stones", "jewels-and-stones")
    assert s.numJewelsInStones("aA", "aAAbbbb") == 3
    assert s.numJewelsInStones("z", "ZZ") == 0
    rng = random.Random(771)
    letters = "abcABC"
    for _ in range(200):
        jewels = "".join(rng.sample(letters, rng.randint(1, 6)))
        stones = "".join(rng.choice(letters) for _ in range(rng.randint(1, 30)))
        assert s.numJewelsInStones(jewels, stones) == sum(stones.count(j) for j in jewels)


def _swim_brute(grid):
    n = len(grid)
    for t in range(n * n):
        if grid[0][0] > t:
            continue
        seen = {(0, 0)}
        q = deque([(0, 0)])
        while q:
            r, c = q.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] <= t:
                    seen.add((nr, nc))
                    q.append((nr, nc))
        if (n - 1, n - 1) in seen:
            return t


def test_778_swim_in_rising_water():
    s = sol("778-swim-in-rising-water", "swim-in-rising-water")
    assert s.swimInWater([[0, 2], [1, 3]]) == 3
    grid = [
        [0, 1, 2, 3, 4],
        [24, 23, 22, 21, 5],
        [12, 13, 14, 15, 16],
        [11, 17, 18, 19, 20],
        [10, 9, 8, 7, 6],
    ]
    assert s.swimInWater(grid) == 16
    assert s.swimInWater([[0]]) == 0
    rng = random.Random(778)
    for _ in range(100):
        n = rng.randint(1, 6)
        vals = list(range(n * n))
        rng.shuffle(vals)
        g = [vals[i * n:(i + 1) * n] for i in range(n)]
        assert s.swimInWater(g) == _swim_brute(g)


def _grammar_brute(n, k):
    row = "0"
    for _ in range(n - 1):
        row = "".join("01" if ch == "0" else "10" for ch in row)
    return int(row[k - 1])


def test_779_k_th_symbol_in_grammar():
    s = sol("779-k-th-symbol-in-grammar", "k-th-symbol-in-grammar")
    assert s.kthGrammar(1, 1) == 0
    assert s.kthGrammar(2, 1) == 0
    assert s.kthGrammar(2, 2) == 1
    for n in range(1, 11):
        for k in range(1, 2 ** (n - 1) + 1):
            assert s.kthGrammar(n, k) == _grammar_brute(n, k)
    assert s.kthGrammar(30, 2 ** 29) in (0, 1)


def _reach_brute(sx, sy, tx, ty):
    seen = set()
    stack = [(sx, sy)]
    while stack:
        x, y = stack.pop()
        if (x, y) == (tx, ty):
            return True
        if (x, y) in seen or x > tx or y > ty:
            continue
        seen.add((x, y))
        stack.append((x, x + y))
        stack.append((x + y, y))
    return False


def test_780_reaching_points():
    s = sol("780-reaching-points", "reaching-points")
    assert s.reachingPoints(1, 1, 3, 5) is True
    assert s.reachingPoints(1, 1, 2, 2) is False
    assert s.reachingPoints(1, 1, 1, 1) is True
    assert s.reachingPoints(1, 1, 10 ** 9, 1) is True
    for sx in range(1, 6):
        for sy in range(1, 6):
            for tx in range(1, 16):
                for ty in range(1, 16):
                    assert s.reachingPoints(sx, sy, tx, ty) == _reach_brute(sx, sy, tx, ty), (sx, sy, tx, ty)


def test_781_rabbits_in_forest():
    s = sol("781-rabbits-in-forest", "rabbits-in-forest")
    assert s.numRabbits([1, 1, 2]) == 5
    assert s.numRabbits([10, 10, 10]) == 11
    assert s.numRabbits([0, 0, 0]) == 3
    rng = random.Random(781)
    for _ in range(200):
        ans = [rng.randint(0, 4) for _ in range(rng.randint(1, 20))]
        expected = sum(-(-c // (x + 1)) * (x + 1) for x, c in Counter(ans).items())
        assert s.numRabbits(ans) == expected


def test_783_minimum_distance_between_bst_nodes():
    s = sol("783-minimum-distance-between-bst-nodes", "minimum-distance-between-bst-nodes")
    assert s.minDiffInBST(build_tree([4, 2, 6, 1, 3])) == 1
    assert s.minDiffInBST(build_tree([1, 0, 48, None, None, 12, 49])) == 1
    assert s.minDiffInBST(build_tree([5, 0, 100])) == 5
    rng = random.Random(783)
    for _ in range(100):
        vals = rng.sample(range(0, 200), rng.randint(2, 15))
        root = None
        nodes = {}

        # insert into BST via a simple dict-based construction, then serialize level order
        def insert(node, v):
            if v < node["v"]:
                if node["l"] is None:
                    node["l"] = {"v": v, "l": None, "r": None}
                else:
                    insert(node["l"], v)
            else:
                if node["r"] is None:
                    node["r"] = {"v": v, "l": None, "r": None}
                else:
                    insert(node["r"], v)

        root = {"v": vals[0], "l": None, "r": None}
        for v in vals[1:]:
            insert(root, v)
        out, q = [], deque([root])
        while q:
            nd = q.popleft()
            if nd is None:
                out.append(None)
                continue
            out.append(nd["v"])
            q.append(nd["l"])
            q.append(nd["r"])
        while out and out[-1] is None:
            out.pop()
        sv = sorted(vals)
        assert s.minDiffInBST(build_tree(out)) == min(b - a for a, b in zip(sv, sv[1:]))


def _bip_brute(graph):
    n = len(graph)
    for mask in range(1 << n):
        if all(((mask >> u) & 1) != ((mask >> v) & 1) for u in range(n) for v in graph[u]):
            return True
    return False


def test_785_is_graph_bipartite():
    s = sol("785-is-graph-bipartite", "is-graph-bipartite")
    assert s.isBipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]) is False
    assert s.isBipartite([[1, 3], [0, 2], [1, 3], [0, 2]]) is True
    assert s.isBipartite([[], []]) is True
    # disconnected: bipartite component first, odd cycle in a later one
    assert s.isBipartite([[1], [0], [3, 4], [2, 4], [2, 3]]) is False
    rng = random.Random(785)
    for _ in range(300):
        n = rng.randint(1, 8)
        adj = [set() for _ in range(n)]
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.3:
                    adj[u].add(v)
                    adj[v].add(u)
        g = [sorted(a) for a in adj]
        assert s.isBipartite(g) == _bip_brute(g)
