import itertools
import math
import random

from helpers import TreeNode, build_tree, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_graph_valid_tree():
    s = _sol("261-graph-valid-tree", "graph-valid-tree")
    assert s.validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True
    assert s.validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
    assert s.validTree(1, []) is True
    assert s.validTree(2, []) is False  # disconnected
    assert s.validTree(4, [[0, 1], [2, 3], [1, 0]]) is False  # cycle + disconnected
    rng = random.Random(1)
    for _ in range(300):
        n = rng.randint(1, 7)
        edges = [[rng.randrange(n), rng.randrange(n)] for _ in range(rng.randint(0, n + 1))]
        edges = [e for e in edges if e[0] != e[1]]
        # reference: connected via DFS and n-1 edges
        adj = {i: [] for i in range(n)}
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        seen, st = {0}, [0]
        while st:
            for y in adj[st.pop()]:
                if y not in seen:
                    seen.add(y)
                    st.append(y)
        expected = len(seen) == n and len(edges) == n - 1
        assert s.validTree(n, edges) is expected


def test_perfect_squares():
    s = _sol("279-perfect-squares", "perfect-squares")
    assert s.numSquares(12) == 3
    assert s.numSquares(13) == 2
    assert s.numSquares(1) == 1
    assert s.numSquares(4) == 1
    assert s.numSquares(7) == 4
    # Lagrange: never more than 4; perfect squares give 1
    for n in range(1, 200):
        r = s.numSquares(n)
        assert 1 <= r <= 4
        assert (r == 1) == (math.isqrt(n) ** 2 == n)


def test_best_time_cooldown():
    s = _sol("309-best-time-to-buy-and-sell-stock-with-cooldown",
             "best-time-to-buy-and-sell-stock-with-cooldown")
    assert s.maxProfit([1, 2, 3, 0, 2]) == 3
    assert s.maxProfit([1]) == 0
    assert s.maxProfit([]) == 0
    assert s.maxProfit([5, 4, 3]) == 0
    assert s.maxProfit([1, 2, 4]) == 3

    def brute(prices):
        n = len(prices)
        best = 0

        def go(i, holding, cash):
            nonlocal best
            if i >= n:
                best = max(best, cash)
                return
            go(i + 1, holding, cash)
            if holding is None:
                go(i + 1, prices[i], cash - prices[i])
            else:
                go(i + 2, None, cash + prices[i])  # sell, then cooldown day

        go(0, None, 0)
        return best

    rng = random.Random(2)
    for _ in range(200):
        prices = [rng.randint(0, 8) for _ in range(rng.randint(0, 9))]
        assert s.maxProfit(prices) == brute(prices)


def test_house_robber_iii():
    s = _sol("337-house-robber-iii", "house-robber-iii")
    assert s.rob(build_tree([3, 2, 3, None, 3, None, 1])) == 7
    assert s.rob(build_tree([3, 4, 5, 1, 3, None, 1])) == 9
    assert s.rob(None) == 0
    assert s.rob(TreeNode(5)) == 5

    def brute(node):
        # (rob, skip) via recursion
        if node is None:
            return 0, 0
        lr, ls = brute(node.left)
        rr, rs = brute(node.right)
        return node.val + ls + rs, max(lr, ls) + max(rr, rs)

    rng = random.Random(3)
    for _ in range(100):
        n = rng.randint(1, 12)
        nodes = [TreeNode(rng.randint(0, 20)) for _ in range(n)]
        for i in range(1, n):
            for _ in range(20):
                p = nodes[rng.randrange(i)]
                side = rng.choice(["left", "right"])
                if getattr(p, side) is None:
                    setattr(p, side, nodes[i])
                    break
        # keep only attached nodes' reference result
        assert s.rob(nodes[0]) == max(brute(nodes[0]))

    # deep skewed tree must not hit recursion limit
    root = TreeNode(1)
    cur = root
    for _ in range(5000):
        cur.right = TreeNode(1)
        cur = cur.right
    assert s.rob(root) == 2501


def test_find_all_anagrams():
    s = _sol("438-find-all-anagrams-in-a-string", "find-all-anagrams-in-a-string")
    assert s.findAnagrams("cbaebabacd", "abc") == [0, 6]
    assert s.findAnagrams("abab", "ab") == [0, 1, 2]
    assert s.findAnagrams("a", "ab") == []
    assert s.findAnagrams("aaaa", "a") == [0, 1, 2, 3]
    rng = random.Random(4)
    for _ in range(200):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(0, 12)))
        p = "".join(rng.choice("abc") for _ in range(rng.randint(1, 4)))
        expected = [i for i in range(len(t) - len(p) + 1)
                    if sorted(t[i:i + len(p)]) == sorted(p)]
        assert s.findAnagrams(t, p) == expected


def test_permutation_in_string():
    s = _sol("567-permutation-in-string", "permutation-in-string")
    assert s.checkInclusion("ab", "eidbaooo") is True
    assert s.checkInclusion("ab", "eidboaoo") is False
    assert s.checkInclusion("abc", "ab") is False
    assert s.checkInclusion("a", "a") is True
    rng = random.Random(5)
    for _ in range(200):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 4)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 10)))
        perms = {"".join(p) for p in itertools.permutations(a)}
        expected = any(b[i:i + len(a)] in perms for i in range(len(b) - len(a) + 1))
        assert s.checkInclusion(a, b) is expected


def test_network_delay_time():
    s = _sol("743-network-delay-time", "network-delay-time")
    assert s.networkDelayTime([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
    assert s.networkDelayTime([[1, 2, 1]], 2, 1) == 1
    assert s.networkDelayTime([[1, 2, 1]], 2, 2) == -1
    assert s.networkDelayTime([], 1, 1) == 0
    rng = random.Random(6)
    for _ in range(150):
        n = rng.randint(1, 6)
        times = [[rng.randint(1, n), rng.randint(1, n), rng.randint(0, 9)]
                 for _ in range(rng.randint(0, 12))]
        k = rng.randint(1, n)
        inf = float("inf")
        d = [inf] * (n + 1)
        d[k] = 0
        for _ in range(n):  # Bellman-Ford
            for u, v, w in times:
                if d[u] + w < d[v]:
                    d[v] = d[u] + w
        m = max(d[1:])
        assert s.networkDelayTime(times, n, k) == (-1 if m == inf else m)


def test_house_robber_ii():
    s = _sol("213-house-robber-ii", "house-robber-ii")
    assert s.rob([2, 3, 2]) == 3
    assert s.rob([1, 2, 3, 1]) == 4
    assert s.rob([1, 2, 3]) == 3
    assert s.rob([5]) == 5
    assert s.rob([]) == 0
    assert s.rob([2, 7]) == 7
    rng = random.Random(7)
    for _ in range(200):
        nums = [rng.randint(0, 15) for _ in range(rng.randint(1, 10))]
        n = len(nums)
        best = 0
        for mask in range(1 << n):
            picked = [mask >> i & 1 for i in range(n)]
            if n > 1 and any(picked[i] and picked[(i + 1) % n] for i in range(n)):
                continue
            best = max(best, sum(x for x, p in zip(nums, picked) if p))
        assert s.rob(nums) == best
