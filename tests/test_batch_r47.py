import random
from collections import Counter

from helpers import build_tree, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def _inorder(root):
    out, st, cur = [], [], root
    while st or cur:
        while cur:
            st.append(cur)
            cur = cur.left
        cur = st.pop()
        out.append(cur.val)
        cur = cur.right
    return out


def test_find_mode_in_bst():
    s = _sol("501-find-mode-in-binary-search-tree", "find-mode-in-binary-search-tree")
    assert s.findMode(build_tree([1, None, 2, 2])) == [2]
    assert s.findMode(build_tree([0])) == [0]
    assert sorted(s.findMode(build_tree([1, None, 2]))) == [1, 2]
    rng = random.Random(1)
    for _ in range(100):
        vals = sorted(rng.randint(0, 6) for _ in range(rng.randint(1, 15)))
        order = vals[:]
        rng.shuffle(order)
        tree = None
        for v in order:
            tree = _insert(tree, v)
        cnt = Counter(_inorder(tree))
        top = max(cnt.values())
        assert sorted(s.findMode(tree)) == sorted(k for k, c in cnt.items() if c == top)


def _insert(root, v):
    TreeNode = type(build_tree([0]))
    if root is None:
        return TreeNode(v)
    cur = root
    while True:
        if v <= cur.val:
            if cur.left is None:
                cur.left = TreeNode(v)
                return root
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = TreeNode(v)
                return root
            cur = cur.right


def test_ipo():
    s = _sol("502-ipo", "ipo")
    assert s.findMaximizedCapital(2, 0, [1, 2, 3], [0, 1, 1]) == 4
    assert s.findMaximizedCapital(3, 0, [1, 2, 3], [0, 1, 2]) == 6
    assert s.findMaximizedCapital(1, 0, [1], [1]) == 0
    rng = random.Random(2)
    for _ in range(200):
        n = rng.randint(1, 7)
        k = rng.randint(1, 5)
        w = rng.randint(0, 5)
        p = [rng.randint(0, 6) for _ in range(n)]
        c = [rng.randint(0, 8) for _ in range(n)]

        def brute(k, w, used):
            best = w
            if k == 0:
                return best
            for i in range(n):
                if not used >> i & 1 and c[i] <= w:
                    best = max(best, brute(k - 1, w + p[i], used | 1 << i))
            return best

        assert s.findMaximizedCapital(k, w, p, c) == brute(k, w, 0)


def test_next_greater_element_ii():
    s = _sol("503-next-greater-element-ii", "next-greater-element-ii")
    assert s.nextGreaterElements([1, 2, 1]) == [2, -1, 2]
    assert s.nextGreaterElements([1, 2, 3, 4, 3]) == [2, 3, 4, -1, 4]
    assert s.nextGreaterElements([5]) == [-1]
    rng = random.Random(3)
    for _ in range(200):
        a = [rng.randint(-5, 5) for _ in range(rng.randint(1, 12))]
        n = len(a)
        exp = []
        for i in range(n):
            r = -1
            for d in range(1, n):
                if a[(i + d) % n] > a[i]:
                    r = a[(i + d) % n]
                    break
            exp.append(r)
        assert s.nextGreaterElements(a) == exp


def test_base_7():
    s = _sol("504-base-7", "base-7")
    assert s.convertToBase7(100) == "202"
    assert s.convertToBase7(-7) == "-10"
    assert s.convertToBase7(0) == "0"
    for n in range(-500, 501):
        got = s.convertToBase7(n)
        assert int(got, 7) == n


def test_perfect_number():
    s = _sol("507-perfect-number", "perfect-number")
    assert s.checkPerfectNumber(28) is True
    assert s.checkPerfectNumber(7) is False
    assert s.checkPerfectNumber(1) is False
    for n in range(1, 2000):
        exp = sum(d for d in range(1, n) if n % d == 0) == n
        assert s.checkPerfectNumber(n) == exp
    assert s.checkPerfectNumber(33550336) is True


def test_most_frequent_subtree_sum():
    s = _sol("508-most-frequent-subtree-sum", "most-frequent-subtree-sum")
    assert sorted(s.findFrequentTreeSum(build_tree([5, 2, -3]))) == [-3, 2, 4]
    assert s.findFrequentTreeSum(build_tree([5, 2, -5])) == [2]
    assert s.findFrequentTreeSum(build_tree([7])) == [7]
    rng = random.Random(4)
    for _ in range(100):
        n = rng.randint(1, 15)
        vals = [rng.randint(-3, 3) for _ in range(n)]
        root = build_tree(vals)

        def rec(node, acc):
            if node is None:
                return 0
            t = node.val + rec(node.left, acc) + rec(node.right, acc)
            acc[t] += 1
            return t

        acc = Counter()
        rec(root, acc)
        top = max(acc.values())
        assert sorted(s.findFrequentTreeSum(root)) == sorted(k for k, c in acc.items() if c == top)


def test_freedom_trail():
    s = _sol("514-freedom-trail", "freedom-trail")
    assert s.findRotateSteps("godding", "gd") == 4
    assert s.findRotateSteps("godding", "godding") == 13
    assert s.findRotateSteps("a", "aaa") == 3
    rng = random.Random(5)
    for _ in range(100):
        n = rng.randint(1, 7)
        ring = "".join(rng.choice("abc") for _ in range(n))
        key = "".join(rng.choice(sorted(set(ring))) for _ in range(rng.randint(1, 5)))

        def brute(pos, i):
            if i == len(key):
                return 0
            best = float("inf")
            for j, ch in enumerate(ring):
                if ch == key[i]:
                    d = abs(j - pos)
                    best = min(best, min(d, n - d) + 1 + brute(j, i + 1))
            return best

        assert s.findRotateSteps(ring, key) == brute(0, 0)


def test_longest_palindromic_subsequence():
    s = _sol("516-longest-palindromic-subsequence", "longest-palindromic-subsequence")
    assert s.longestPalindromeSubseq("bbbab") == 4
    assert s.longestPalindromeSubseq("cbbd") == 2
    assert s.longestPalindromeSubseq("a") == 1
    rng = random.Random(6)
    for _ in range(200):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        best = 0
        for m in range(1 << len(t)):
            sub = [t[i] for i in range(len(t)) if m >> i & 1]
            if sub == sub[::-1]:
                best = max(best, len(sub))
        assert s.longestPalindromeSubseq(t) == best
    assert s.longestPalindromeSubseq("a" * 1000) == 1000
