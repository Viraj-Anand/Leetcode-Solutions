"""Tests for batch r79: 913, 924, 925, 926, 927, 928, 929, 930."""
import itertools
import random

from helpers import load_solution


def sol(folder, slug, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", class_name=class_name)


def test_913_examples():
    s = sol("913-cat-and-mouse", "cat-and-mouse")
    assert s.catMouseGame([[2, 5], [3], [0, 4, 5], [1, 4, 5], [2, 3], [0, 2, 3]]) == 0
    assert s.catMouseGame([[1, 3], [0], [3], [0, 2]]) == 1


def _cat_mouse_brute(graph):
    # Iterative fixpoint over all states, independent of the BFS implementation.
    n = len(graph)
    res = {}
    for m in range(n):
        for c in range(n):
            for t in range(2):
                if m == 0:
                    res[(m, c, t)] = 1
                elif m == c:
                    res[(m, c, t)] = 2
                else:
                    res[(m, c, t)] = 0
    changed = True
    while changed:
        changed = False
        for m in range(1, n):
            for c in range(1, n):
                if m == c:
                    continue
                for t in range(2):
                    if res[(m, c, t)]:
                        continue
                    if t == 0:
                        outs = [res[(nm, c, 1)] for nm in graph[m]]
                        win = 1
                    else:
                        outs = [res[(m, nc, 0)] for nc in graph[c] if nc != 0]
                        win = 2
                    lose = 3 - win
                    if win in outs:
                        new = win
                    elif outs and all(o == lose for o in outs):
                        new = lose
                    else:
                        continue
                    res[(m, c, t)] = new
                    changed = True
    return res[(1, 2, 0)]


def test_913_random():
    s = sol("913-cat-and-mouse", "cat-and-mouse")
    rnd = random.Random(913)
    for _ in range(150):
        n = rnd.randint(3, 7)
        adj = [set() for _ in range(n)]
        for i in range(n):
            j = rnd.choice([x for x in range(n) if x != i])
            adj[i].add(j)
            adj[j].add(i)
        for _ in range(rnd.randint(0, n)):
            i, j = rnd.sample(range(n), 2)
            adj[i].add(j)
            adj[j].add(i)
        # the cat must always be able to move without entering node 0
        if any(not (adj[c] - {0}) for c in range(1, n)):
            continue
        graph = [sorted(a) for a in adj]
        assert s.catMouseGame(graph) == _cat_mouse_brute(graph), graph


def _spread(graph, initial):
    n = len(graph)
    seen = set(initial)
    stack = list(initial)
    while stack:
        u = stack.pop()
        for v in range(n):
            if graph[u][v] and v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen)


def _spread_removed(graph, initial, x):
    # node x is removed entirely, along with its edges
    n = len(graph)
    seen = {v for v in initial if v != x}
    stack = list(seen)
    while stack:
        u = stack.pop()
        for v in range(n):
            if v != x and graph[u][v] and v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen)


def _random_graph(rnd, n):
    g = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if rnd.random() < 0.25:
                g[i][j] = g[j][i] = 1
    return g


def test_924_examples():
    s = sol("924-minimize-malware-spread", "minimize-malware-spread")
    assert s.minMalwareSpread([[1, 1, 0], [1, 1, 0], [0, 0, 1]], [0, 1]) == 0
    assert s.minMalwareSpread([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [0, 2]) == 0
    assert s.minMalwareSpread([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [1, 2]) == 1


def test_924_random():
    s = sol("924-minimize-malware-spread", "minimize-malware-spread")
    rnd = random.Random(924)
    for _ in range(200):
        n = rnd.randint(2, 8)
        g = _random_graph(rnd, n)
        initial = rnd.sample(range(n), rnd.randint(1, n))
        best = min(initial, key=lambda x: (_spread(g, [v for v in initial if v != x]), x))
        assert s.minMalwareSpread(g, initial) == best, (g, initial)


def test_928_examples():
    s = sol("928-minimize-malware-spread-ii", "minimize-malware-spread-ii")
    assert s.minMalwareSpread([[1, 1, 0], [1, 1, 0], [0, 0, 1]], [0, 1]) == 0
    assert s.minMalwareSpread([[1, 1, 0], [1, 1, 1], [0, 1, 1]], [0, 1]) == 1
    assert s.minMalwareSpread([[1, 1, 0, 0], [1, 1, 1, 0], [0, 1, 1, 1], [0, 0, 1, 1]], [0, 1]) == 1


def test_928_random():
    s = sol("928-minimize-malware-spread-ii", "minimize-malware-spread-ii")
    rnd = random.Random(928)
    for _ in range(200):
        n = rnd.randint(3, 8)
        g = _random_graph(rnd, n)
        initial = rnd.sample(range(n), rnd.randint(1, n - 1))
        best = min(initial, key=lambda x: (_spread_removed(g, initial, x), x))
        assert s.minMalwareSpread(g, initial) == best, (g, initial)


def test_925_examples():
    s = sol("925-long-pressed-name", "long-pressed-name")
    assert s.isLongPressedName("alex", "aaleex") is True
    assert s.isLongPressedName("saeed", "ssaaedd") is False
    assert s.isLongPressedName("a", "b") is False
    assert s.isLongPressedName("abc", "ab") is False
    assert s.isLongPressedName("leelee", "lleeelee") is True


def _long_pressed_brute(name, typed):
    def runs(x):
        return [(k, len(list(g))) for k, g in itertools.groupby(x)]
    a, b = runs(name), runs(typed)
    return len(a) == len(b) and all(c1 == c2 and n1 <= n2 for (c1, n1), (c2, n2) in zip(a, b))


def test_925_random():
    s = sol("925-long-pressed-name", "long-pressed-name")
    rnd = random.Random(925)
    for _ in range(500):
        name = "".join(rnd.choice("ab") for _ in range(rnd.randint(1, 6)))
        typed = "".join(rnd.choice("ab") for _ in range(rnd.randint(1, 9)))
        assert s.isLongPressedName(name, typed) == _long_pressed_brute(name, typed)
        # a genuinely long-pressed variant is always accepted
        pressed = "".join(ch * rnd.randint(1, 3) for ch in name)
        assert s.isLongPressedName(name, pressed) is True


def test_926_examples():
    s = sol("926-flip-string-to-monotone-increasing", "flip-string-to-monotone-increasing")
    assert s.minFlipsMonoIncr("00110") == 1
    assert s.minFlipsMonoIncr("010110") == 2
    assert s.minFlipsMonoIncr("00011000") == 2
    assert s.minFlipsMonoIncr("0") == 0
    assert s.minFlipsMonoIncr("1110") == 1


def test_926_random():
    s = sol("926-flip-string-to-monotone-increasing", "flip-string-to-monotone-increasing")
    rnd = random.Random(926)
    for _ in range(300):
        t = "".join(rnd.choice("01") for _ in range(rnd.randint(1, 12)))
        brute = min(t[:i].count("1") + t[i:].count("0") for i in range(len(t) + 1))
        assert s.minFlipsMonoIncr(t) == brute, t


def _three_valid(arr, res):
    n = len(arr)
    if res == [-1, -1]:
        return False
    i, j = res
    if not (0 <= i and i + 1 < j <= n - 1):
        return False
    v = [int("".join(map(str, p)), 2) for p in (arr[:i + 1], arr[i + 1:j], arr[j:])]
    return v[0] == v[1] == v[2]


def test_927_examples():
    s = sol("927-three-equal-parts", "three-equal-parts")
    assert s.threeEqualParts([1, 0, 1, 0, 1]) == [0, 3]
    assert s.threeEqualParts([1, 1, 0, 1, 1]) == [-1, -1]
    assert s.threeEqualParts([1, 1, 0, 0, 1]) == [0, 2]
    assert _three_valid([0, 0, 0], s.threeEqualParts([0, 0, 0]))


def test_927_random():
    s = sol("927-three-equal-parts", "three-equal-parts")
    rnd = random.Random(927)
    for _ in range(600):
        n = rnd.randint(3, 11)
        arr = [rnd.choice([0, 0, 1]) for _ in range(n)]
        possible = any(_three_valid(arr, [i, j]) for i in range(n - 2) for j in range(i + 2, n))
        res = s.threeEqualParts(arr)
        if possible:
            assert _three_valid(arr, res), (arr, res)
        else:
            assert res == [-1, -1], (arr, res)


def test_929_examples():
    s = sol("929-unique-email-addresses", "unique-email-addresses")
    assert s.numUniqueEmails(["test.email+alex@leetcode.com", "test.e.mail+bob.cathy@leetcode.com",
                              "testemail+david@lee.tcode.com"]) == 2
    assert s.numUniqueEmails(["a@leetcode.com", "b@leetcode.com", "c@leetcode.com"]) == 3
    assert s.numUniqueEmails(["a.b@x.com", "ab+z@x.com", "ab@y.com"]) == 2


def test_930_examples():
    s = sol("930-binary-subarrays-with-sum", "binary-subarrays-with-sum")
    assert s.numSubarraysWithSum([1, 0, 1, 0, 1], 2) == 4
    assert s.numSubarraysWithSum([0, 0, 0, 0, 0], 0) == 15
    assert s.numSubarraysWithSum([1], 0) == 0


def test_930_random():
    s = sol("930-binary-subarrays-with-sum", "binary-subarrays-with-sum")
    rnd = random.Random(930)
    for _ in range(300):
        n = rnd.randint(1, 14)
        nums = [rnd.randint(0, 1) for _ in range(n)]
        goal = rnd.randint(0, n)
        brute = sum(sum(nums[i:j]) == goal for i in range(n) for j in range(i + 1, n + 1))
        assert s.numSubarraysWithSum(nums, goal) == brute
