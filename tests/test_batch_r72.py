"""Tests for 861-868."""
import random
from collections import deque
from itertools import product

from helpers import build_tree, load_solution, tree_to_list


def _sol(folder, slug, *args, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=class_name)


def test_861():
    s = _sol("861-score-after-flipping-matrix", "score-after-flipping-matrix")
    assert s.matrixScore([[0, 0, 1, 1], [1, 0, 1, 0], [1, 1, 0, 0]]) == 39
    assert s.matrixScore([[0]]) == 1

    def brute(g):
        m, n = len(g), len(g[0])
        best = 0
        for rmask in range(1 << m):
            rows = [[v ^ ((rmask >> i) & 1) for v in g[i]] for i in range(m)]
            total = 0
            for j in range(n):
                ones = sum(r[j] for r in rows)
                total += max(ones, m - ones) * (1 << (n - 1 - j))
            best = max(best, total)
        return best

    rng = random.Random(861)
    for _ in range(60):
        m, n = rng.randint(1, 4), rng.randint(1, 4)
        g = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        assert s.matrixScore([r[:] for r in g]) == brute(g)


def test_862():
    s = _sol("862-shortest-subarray-with-sum-at-least-k", "shortest-subarray-with-sum-at-least-k")
    assert s.shortestSubarray([1], 1) == 1
    assert s.shortestSubarray([1, 2], 4) == -1
    assert s.shortestSubarray([2, -1, 2], 3) == 3

    rng = random.Random(862)
    for _ in range(300):
        nums = [rng.randint(-5, 8) for _ in range(rng.randint(1, 12))]
        k = rng.randint(1, 15)
        best = -1
        for i in range(len(nums)):
            t = 0
            for j in range(i, len(nums)):
                t += nums[j]
                if t >= k and (best == -1 or j - i + 1 < best):
                    best = j - i + 1
        assert s.shortestSubarray(nums, k) == best


def _find(root, val):
    stack = [root]
    while stack:
        n = stack.pop()
        if n is None:
            continue
        if n.val == val:
            return n
        stack += [n.left, n.right]


def test_863():
    s = _sol("863-all-nodes-distance-k-in-binary-tree", "all-nodes-distance-k-in-binary-tree")
    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    assert sorted(s.distanceK(root, _find(root, 5), 2)) == [1, 4, 7]
    assert s.distanceK(root, _find(root, 5), 0) == [5]
    one = build_tree([1])
    assert s.distanceK(one, one, 3) == []

    def brute(root, target, k):
        adj, stack = {}, [root]
        while stack:
            n = stack.pop()
            for c in (n.left, n.right):
                if c:
                    adj.setdefault(n.val, []).append(c.val)
                    adj.setdefault(c.val, []).append(n.val)
                    stack.append(c)
        dist, dq = {target: 0}, deque([target])
        while dq:
            u = dq.popleft()
            for v in adj.get(u, []):
                if v not in dist:
                    dist[v] = dist[u] + 1
                    dq.append(v)
        return sorted(v for v, d in dist.items() if d == k)

    rng = random.Random(863)
    for _ in range(100):
        n = rng.randint(1, 15)
        vals = list(range(n))
        rng.shuffle(vals)
        nodes = [None] * n
        # build random tree by attaching to free slots
        arr = [vals[0]]
        slots = [(0, "l"), (0, "r")]
        shape = {0: [None, None]}
        nodes_list = [vals[0]]
        for v in vals[1:]:
            pi, side = slots.pop(rng.randrange(len(slots)))
            shape[pi][0 if side == "l" else 1] = len(nodes_list)
            shape[len(nodes_list)] = [None, None]
            nodes_list.append(v)
            slots += [(len(nodes_list) - 1, "l"), (len(nodes_list) - 1, "r")]
        out, dq = [], deque([0])
        while dq:
            i = dq.popleft()
            if i is None:
                out.append(None)
                continue
            out.append(nodes_list[i])
            dq.extend(shape[i])
        while out[-1] is None:
            out.pop()
        root = build_tree(out)
        t = rng.choice(vals)
        k = rng.randint(0, 5)
        assert sorted(s.distanceK(root, _find(root, t), k)) == brute(root, t, k)


def test_864():
    s = _sol("864-shortest-path-to-get-all-keys", "shortest-path-to-get-all-keys")
    assert s.shortestPathAllKeys(["@.a..", "###.#", "b.A.B"]) == 8
    assert s.shortestPathAllKeys(["@..aA", "..B#.", "....b"]) == 6
    assert s.shortestPathAllKeys(["@Aa"]) == -1
    assert s.shortestPathAllKeys(["@a"]) == 1


def test_865():
    s = _sol("865-smallest-subtree-with-all-the-deepest-nodes", "smallest-subtree-with-all-the-deepest-nodes")
    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    assert tree_to_list(s.subtreeWithAllDeepest(root)) == [2, 7, 4]
    assert tree_to_list(s.subtreeWithAllDeepest(build_tree([1]))) == [1]
    assert tree_to_list(s.subtreeWithAllDeepest(build_tree([0, 1, 3, None, 2]))) == [2]


def test_866():
    s = _sol("866-prime-palindrome", "prime-palindrome")
    assert s.primePalindrome(6) == 7
    assert s.primePalindrome(8) == 11
    assert s.primePalindrome(13) == 101
    assert s.primePalindrome(1) == 2

    def is_prime(x):
        if x < 2:
            return False
        i = 2
        while i * i <= x:
            if x % i == 0:
                return False
            i += 1
        return True

    for n in (9989900, 99999999, 100000000):
        assert s.primePalindrome(n) == 100030001
    for n in range(1, 400):
        m = n
        while not (str(m) == str(m)[::-1] and is_prime(m)):
            m += 1
        assert s.primePalindrome(n) == m, n


def test_867():
    s = _sol("867-transpose-matrix", "transpose-matrix")
    assert s.transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    assert s.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert s.transpose([[7]]) == [[7]]


def test_868():
    s = _sol("868-binary-gap", "binary-gap")
    assert s.binaryGap(22) == 2
    assert s.binaryGap(8) == 0
    assert s.binaryGap(5) == 2
    for n in range(1, 2000):
        pos = [i for i, c in enumerate(bin(n)[2:]) if c == "1"]
        want = max((b - a for a, b in zip(pos, pos[1:])), default=0)
        assert s.binaryGap(n) == want
