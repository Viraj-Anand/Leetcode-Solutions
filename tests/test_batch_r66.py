"""Tests for 805, 810, 814-819."""
import random
from collections import deque
from itertools import combinations

from helpers import build_list, build_tree, list_to_values, load_solution, tree_to_list


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


# ---- 805 split array with same average
def _split_brute(nums):
    n = len(nums)
    total = sum(nums)
    for k in range(1, n):
        for c in combinations(range(n), k):
            s = sum(nums[i] for i in c)
            if s * (n - k) == (total - s) * k:
                return True
    return False


def test_805_examples():
    s = _sol("805-split-array-with-same-average", "split-array-with-same-average")
    assert s.splitArraySameAverage([1, 2, 3, 4, 5, 6, 7, 8]) is True
    assert s.splitArraySameAverage([3, 1]) is False
    assert s.splitArraySameAverage([5]) is False
    assert s.splitArraySameAverage([0, 0]) is True


def test_805_random():
    s = _sol("805-split-array-with-same-average", "split-array-with-same-average")
    rng = random.Random(805)
    for _ in range(300):
        nums = [rng.randint(0, 9) for _ in range(rng.randint(1, 10))]
        assert s.splitArraySameAverage(nums) == _split_brute(nums), nums


# ---- 810 chalkboard xor game
def _xor_brute(nums):
    from functools import lru_cache

    @lru_cache(None)
    def win(state):  # state: sorted tuple; True if player to move wins
        x = 0
        for v in state:
            x ^= v
        if x == 0:
            return True
        for i in range(len(state)):
            rest = state[:i] + state[i + 1:]
            y = 0
            for v in rest:
                y ^= v
            if y != 0 and not win(rest):
                return True
        return False

    return win(tuple(sorted(nums)))


def test_810_examples():
    s = _sol("810-chalkboard-xor-game", "chalkboard-xor-game")
    assert s.xorGame([1, 1, 2]) is False
    assert s.xorGame([0, 1]) is True
    assert s.xorGame([1, 2, 3]) is True


def test_810_random():
    s = _sol("810-chalkboard-xor-game", "chalkboard-xor-game")
    rng = random.Random(810)
    for _ in range(300):
        nums = [rng.randint(0, 7) for _ in range(rng.randint(1, 9))]
        assert s.xorGame(nums) == _xor_brute(nums), nums


# ---- 814 binary tree pruning
def _prune_ref(t):
    """Reference on nested (val, left, right) tuples."""
    if t is None:
        return None
    v, l, r = t
    l, r = _prune_ref(l), _prune_ref(r)
    if v == 0 and l is None and r is None:
        return None
    return (v, l, r)


def _rand_tuple(rng, depth):
    if depth == 0 or rng.random() < 0.25:
        return None
    return (rng.randint(0, 1), _rand_tuple(rng, depth - 1), _rand_tuple(rng, depth - 1))


def _tuple_to_level(t):
    if t is None:
        return []
    out, q = [], deque([t])
    while q:
        n = q.popleft()
        if n is None:
            out.append(None)
            continue
        out.append(n[0])
        q.append(n[1])
        q.append(n[2])
    while out and out[-1] is None:
        out.pop()
    return out


def test_814_examples():
    s = _sol("814-binary-tree-pruning", "binary-tree-pruning")
    assert tree_to_list(s.pruneTree(build_tree([1, None, 0, 0, 1]))) == [1, None, 0, None, 1]
    assert tree_to_list(s.pruneTree(build_tree([1, 0, 1, 0, 0, 0, 1]))) == [1, None, 1, None, 1]
    assert tree_to_list(s.pruneTree(build_tree([1, 1, 0, 1, 1, 0, 1, 0]))) == [1, 1, 0, 1, 1, None, 1]
    assert s.pruneTree(build_tree([0])) is None


def test_814_random():
    s = _sol("814-binary-tree-pruning", "binary-tree-pruning")
    rng = random.Random(814)
    for _ in range(200):
        t = _rand_tuple(rng, 5)
        lvl = _tuple_to_level(t)
        got = tree_to_list(s.pruneTree(build_tree(lvl))) if lvl else []
        assert got == _tuple_to_level(_prune_ref(t)), lvl


# ---- 815 bus routes
def _bus_brute(routes, source, target):
    if source == target:
        return 0
    stops = {x for r in routes for x in r}
    dist = {source: 0}  # buses taken to reach stop
    q = deque([source])
    while q:
        u = q.popleft()
        for r in routes:
            if u in r:
                for v in r:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        q.append(v)
    return dist.get(target, -1) if target in stops or target == source else -1


def test_815_examples():
    s = _sol("815-bus-routes", "bus-routes")
    assert s.numBusesToDestination([[1, 2, 7], [3, 6, 7]], 1, 6) == 2
    assert s.numBusesToDestination([[7, 12], [4, 5, 15], [6], [15, 19], [9, 12, 13]], 15, 12) == -1
    assert s.numBusesToDestination([[1, 2]], 5, 5) == 0
    assert s.numBusesToDestination([[1, 2]], 1, 9) == -1


def test_815_random():
    s = _sol("815-bus-routes", "bus-routes")
    rng = random.Random(815)
    for _ in range(200):
        routes = [rng.sample(range(10), rng.randint(1, 4)) for _ in range(rng.randint(1, 6))]
        a, b = rng.randrange(10), rng.randrange(10)
        assert s.numBusesToDestination(routes, a, b) == _bus_brute(routes, a, b), (routes, a, b)


# ---- 816 ambiguous coordinates
def test_816_examples():
    s = _sol("816-ambiguous-coordinates", "ambiguous-coordinates")
    assert sorted(s.ambiguousCoordinates("(123)")) == sorted(["(1, 2.3)", "(1, 23)", "(1.2, 3)", "(12, 3)"])
    assert sorted(s.ambiguousCoordinates("(0123)")) == sorted(
        ["(0, 1.23)", "(0, 12.3)", "(0, 123)", "(0.1, 2.3)", "(0.1, 23)", "(0.12, 3)"])
    assert sorted(s.ambiguousCoordinates("(00011)")) == sorted(["(0, 0.011)", "(0.001, 1)"])
    assert s.ambiguousCoordinates("(100)") == ["(10, 0)"]


def _valid_num(x):
    if "." in x:
        w, f = x.split(".")
        return bool(f) and not f.endswith("0") and (w == "0" or not w.startswith("0")) and w != ""
    return x == "0" or not x.startswith("0")


def test_816_random():
    s = _sol("816-ambiguous-coordinates", "ambiguous-coordinates")
    rng = random.Random(816)
    for _ in range(200):
        d = "".join(rng.choice("0012") for _ in range(rng.randint(2, 10)))
        got = s.ambiguousCoordinates(f"({d})")
        assert len(got) == len(set(got))
        for g in got:
            a, b = g[1:-1].split(", ")
            assert _valid_num(a) and _valid_num(b)
            assert (a + b).replace(".", "") == d
        # brute force: every way to place the comma and decimal points
        exp = set()
        for c in range(1, len(d)):
            for p in range(1, len(d[:c]) + 1):
                for q in range(1, len(d[c:]) + 1):
                    x = d[:c][:p] + ("." if p < c else "") + d[:c][p:]
                    y = d[c:][:q] + ("." if q < len(d) - c else "") + d[c:][q:]
                    if _valid_num(x) and _valid_num(y):
                        exp.add(f"({x}, {y})")
        assert set(got) == exp, d


# ---- 817 linked list components
def test_817_examples():
    s = _sol("817-linked-list-components", "linked-list-components")
    assert s.numComponents(build_list([0, 1, 2, 3]), [0, 1, 3]) == 2
    assert s.numComponents(build_list([0, 1, 2, 3, 4]), [0, 3, 1, 4]) == 2
    assert s.numComponents(build_list([0]), [0]) == 1


def test_817_random():
    s = _sol("817-linked-list-components", "linked-list-components")
    rng = random.Random(817)
    for _ in range(200):
        n = rng.randint(1, 15)
        vals = rng.sample(range(n), n)
        nums = rng.sample(range(n), rng.randint(1, n))
        picked = set(nums)
        exp = sum(1 for i, v in enumerate(vals) if v in picked and (i == 0 or vals[i - 1] not in picked))
        assert s.numComponents(build_list(vals), nums) == exp


# ---- 818 race car
def _race_bfs(target):
    q = deque([(0, 1, 0)])
    seen = {(0, 1)}
    while q:
        pos, spd, d = q.popleft()
        if pos == target:
            return d
        for np_, ns in ((pos + spd, spd * 2), (pos, -1 if spd > 0 else 1)):
            if abs(np_) > 2 * target or (np_, ns) in seen:
                continue
            seen.add((np_, ns))
            q.append((np_, ns, d + 1))


def test_818_examples():
    s = _sol("818-race-car", "race-car")
    assert s.racecar(3) == 2
    assert s.racecar(6) == 5
    assert s.racecar(1) == 1


def test_818_matches_bfs():
    s = _sol("818-race-car", "race-car")
    for t in range(1, 120):
        assert s.racecar(t) == _race_bfs(t), t


def test_818_large():
    s = _sol("818-race-car", "race-car")
    assert s.racecar(10000) > 0


# ---- 819 most common word
def test_819_examples():
    s = _sol("819-most-common-word", "most-common-word")
    assert s.mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.", ["hit"]) == "ball"
    assert s.mostCommonWord("a.", []) == "a"
    assert s.mostCommonWord("a, a, a, a, b,b,b,c, c", ["a"]) == "b"
    assert s.mostCommonWord("Bob. hIt, baLl", ["bob", "hit"]) == "ball"
