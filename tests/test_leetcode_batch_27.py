"""Tests for LeetCode 89, 93, 95, 96, 97, 99, 101, 103."""
import random
from functools import lru_cache

from helpers import build_tree, inorder, load_solution, preorder, tree_to_list


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_gray_code():
    s = _sol("89-gray-code", "gray-code")
    assert s.grayCode(2) == [0, 1, 3, 2]
    assert s.grayCode(1) == [0, 1]
    for n in range(1, 11):
        r = s.grayCode(n)
        assert sorted(r) == list(range(1 << n)) and r[0] == 0
        for a, b in zip(r, r[1:] + r[:1]):
            assert bin(a ^ b).count("1") == 1


def _ips(s):
    out = []
    for a in range(1, 4):
        for b in range(1, 4):
            for c in range(1, 4):
                d = len(s) - a - b - c
                if not 1 <= d <= 3:
                    continue
                parts = [s[:a], s[a:a + b], s[a + b:a + b + c], s[a + b + c:]]
                if all(int(p) <= 255 and (len(p) == 1 or p[0] != "0") for p in parts):
                    out.append(".".join(parts))
    return sorted(out)


def test_restore_ip_addresses():
    s = _sol("93-restore-ip-addresses", "restore-ip-addresses")
    assert sorted(s.restoreIpAddresses("25525511135")) == ["255.255.11.135", "255.255.111.35"]
    assert s.restoreIpAddresses("0000") == ["0.0.0.0"]
    assert s.restoreIpAddresses("1") == []
    rng = random.Random(93)
    for _ in range(300):
        d = "".join(rng.choice("0125") for _ in range(rng.randint(1, 14)))
        assert sorted(s.restoreIpAddresses(d)) == _ips(d)


def test_unique_bst_ii():
    s = _sol("95-unique-binary-search-trees-ii", "unique-binary-search-trees-ii")
    assert len(s.generateTrees(3)) == 5
    assert tree_to_list(s.generateTrees(1)[0]) == [1]
    cat = [1, 1, 2, 5, 14, 42, 132, 429, 1430]
    for n in range(1, 9):
        trees = s.generateTrees(n)
        assert len(trees) == cat[n]
        shapes = {tuple(tree_to_list(t)) for t in trees}
        assert len(shapes) == len(trees)
        for t in trees:
            assert inorder(t) == list(range(1, n + 1))


def test_unique_bst():
    s = _sol("96-unique-binary-search-trees", "unique-binary-search-trees")
    assert s.numTrees(3) == 5 and s.numTrees(1) == 1
    cat = [1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796, 58786, 208012, 742900,
           2674440, 9694845, 35357670, 129644790, 477638700, 1767263190]
    for n in range(1, 20):
        assert s.numTrees(n) == cat[n]


def _interleave(a, b, c):
    @lru_cache(None)
    def go(i, j):
        if i + j == len(c):
            return True
        k = i + j
        return (i < len(a) and a[i] == c[k] and go(i + 1, j)) or (j < len(b) and b[j] == c[k] and go(i, j + 1))
    return len(a) + len(b) == len(c) and go(0, 0)


def test_interleaving_string():
    s = _sol("97-interleaving-string", "interleaving-string")
    assert s.isInterleave("aabcc", "dbbca", "aadbbcbcac") is True
    assert s.isInterleave("aabcc", "dbbca", "aadbbbaccc") is False
    assert s.isInterleave("", "", "") is True
    rng = random.Random(97)
    for _ in range(500):
        a = "".join(rng.choice("ab") for _ in range(rng.randint(0, 6)))
        b = "".join(rng.choice("ab") for _ in range(rng.randint(0, 6)))
        c = "".join(rng.choice("ab") for _ in range(len(a) + len(b) + rng.choice([0, 0, 0, 1])))
        assert s.isInterleave(a, b, c) == _interleave(a, b, c)


def test_recover_bst():
    s = _sol("99-recover-binary-search-tree", "recover-binary-search-tree")
    r = build_tree([1, 3, None, None, 2])
    s.recoverTree(r)
    assert tree_to_list(r) == [3, 1, None, None, 2]
    r = build_tree([3, 1, 4, None, None, 2])
    s.recoverTree(r)
    assert tree_to_list(r) == [2, 1, 4, None, None, 3]
    rng = random.Random(99)
    for _ in range(200):
        n = rng.randint(2, 12)
        keys = rng.sample(range(100), n)
        root = None
        # build a BST by insertion; the layout is then fixed
        vals = [keys[0]]
        root = build_tree([keys[0]])
        for k in keys[1:]:
            cur = root
            while True:
                side = "left" if k < cur.val else "right"
                if getattr(cur, side) is None:
                    setattr(cur, side, type(root)(k))
                    break
                cur = getattr(cur, side)
        expected = tree_to_list(root)
        order = []

        def walk(t):
            if t:
                walk(t.left)
                order.append(t)
                walk(t.right)
        walk(root)
        a, b = rng.sample(order, 2)
        a.val, b.val = b.val, a.val
        s.recoverTree(root)
        assert tree_to_list(root) == expected


def _mirror(a, b):
    if a is None or b is None:
        return a is b
    return a.val == b.val and _mirror(a.left, b.right) and _mirror(a.right, b.left)


def test_symmetric_tree():
    s = _sol("101-symmetric-tree", "symmetric-tree")
    assert s.isSymmetric(build_tree([1, 2, 2, 3, 4, 4, 3])) is True
    assert s.isSymmetric(build_tree([1, 2, 2, None, 3, None, 3])) is False
    assert s.isSymmetric(build_tree([1])) is True
    rng = random.Random(101)
    for _ in range(300):
        n = rng.randint(1, 15)
        arr = [rng.randint(1, 2)]
        for _ in range(n):
            arr.append(rng.choice([None, 1, 2]))
        t = build_tree(arr)
        assert s.isSymmetric(t) == _mirror(t.left, t.right)


def _zigzag(root):
    out, level, ltr = [], [root] if root else [], True
    while level:
        vals = [n.val for n in level]
        out.append(vals if ltr else vals[::-1])
        level = [c for n in level for c in (n.left, n.right) if c]
        ltr = not ltr
    return out


def test_zigzag_level_order():
    s = _sol("103-binary-tree-zigzag-level-order-traversal", "binary-tree-zigzag-level-order-traversal")
    assert s.zigzagLevelOrder(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [20, 9], [15, 7]]
    assert s.zigzagLevelOrder(build_tree([1])) == [[1]]
    assert s.zigzagLevelOrder(None) == []
    rng = random.Random(103)
    for _ in range(300):
        arr = [rng.randint(1, 9)] + [rng.choice([None, rng.randint(1, 9)]) for _ in range(rng.randint(0, 14))]
        t = build_tree(arr)
        assert s.zigzagLevelOrder(t) == _zigzag(t)
