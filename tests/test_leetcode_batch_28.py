import random

from helpers import build_list, build_tree, inorder, list_to_values, tree_to_list, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


class _N:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val, self.left, self.right, self.next = val, left, right, next


def _postorder(node):
    if node is None:
        return []
    return _postorder(node.left) + _postorder(node.right) + [node.val]


def _shape_tree(rng, vals):
    """Return (list-form level-order with None) of a random shape holding vals."""
    # Build nested tuples then serialise level-order.
    def mk(vs):
        if not vs:
            return None
        k = rng.randrange(len(vs))
        return (vs[k], mk(vs[:k]), mk(vs[k + 1:]))

    root = mk(vals)
    out, q = [], [root]
    while q:
        cur = q.pop(0)
        if cur is None:
            out.append(None)
            continue
        out.append(cur[0])
        q.extend([cur[1], cur[2]])
    while out and out[-1] is None:
        out.pop()
    return out


def test_106_build_tree_inorder_postorder():
    s = _sol("106-construct-binary-tree-from-inorder-and-postorder-traversal",
             "construct-binary-tree-from-inorder-and-postorder-traversal")
    r = s.buildTree([9, 3, 15, 20, 7], [9, 15, 7, 20, 3])
    assert tree_to_list(r) == [3, 9, 20, None, None, 15, 7]
    assert tree_to_list(s.buildTree([-1], [-1])) == [-1]
    rng = random.Random(106)
    for _ in range(100):
        n = rng.randint(1, 30)
        vals = rng.sample(range(-3000, 3001), n)
        lst = _shape_tree(rng, vals)
        t = build_tree(lst)
        res = s.buildTree(inorder(t), _postorder(t))
        assert tree_to_list(res) == lst


def test_107_level_order_bottom():
    s = _sol("107-binary-tree-level-order-traversal-ii", "binary-tree-level-order-traversal-ii")
    assert s.levelOrderBottom(build_tree([3, 9, 20, None, None, 15, 7])) == [[15, 7], [9, 20], [3]]
    assert s.levelOrderBottom(build_tree([1])) == [[1]]
    assert s.levelOrderBottom(build_tree([])) == []
    rng = random.Random(107)
    for _ in range(50):
        lst = _shape_tree(rng, rng.sample(range(-1000, 1001), rng.randint(1, 25)))
        t = build_tree(lst)
        levels, cur = [], [t]
        while cur:
            levels.append([n.val for n in cur])
            cur = [c for n in cur for c in (n.left, n.right) if c]
        assert s.levelOrderBottom(t) == levels[::-1]


def _height_ok(t):
    def h(n):
        if n is None:
            return 0
        a, b = h(n.left), h(n.right)
        if a < 0 or b < 0 or abs(a - b) > 1:
            return -1
        return max(a, b) + 1
    return h(t) >= 0


def test_109_sorted_list_to_bst():
    s = _sol("109-convert-sorted-list-to-binary-search-tree", "convert-sorted-list-to-binary-search-tree")
    assert s.sortedListToBST(None) is None
    assert tree_to_list(s.sortedListToBST(build_list([1]))) == [1]
    for n in range(0, 60):
        vals = list(range(-30, -30 + n))
        t = s.sortedListToBST(build_list(vals)) if n else s.sortedListToBST(None)
        assert inorder(t) == vals
        assert _height_ok(t)


def test_113_path_sum_ii():
    s = _sol("113-path-sum-ii", "path-sum-ii")
    t = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1])
    assert sorted(s.pathSum(t, 22)) == [[5, 4, 11, 2], [5, 8, 4, 5]]
    assert s.pathSum(build_tree([1, 2, 3]), 5) == []
    assert s.pathSum(build_tree([1, 2]), 1) == []  # 1 is not a leaf
    assert s.pathSum(build_tree([]), 0) == []
    assert s.pathSum(build_tree([-2, None, -3]), -5) == [[-2, -3]]
    rng = random.Random(113)
    for _ in range(100):
        n = rng.randint(1, 20)
        lst = _shape_tree(rng, rng.sample(range(-10, 11), min(n, 21)))
        t = build_tree(lst)
        paths = []

        def go(node, path):
            if node is None:
                return
            path = path + [node.val]
            if not node.left and not node.right:
                paths.append(path)
            go(node.left, path)
            go(node.right, path)

        go(t, [])
        target = rng.choice([sum(p) for p in paths] + [999])
        assert sorted(s.pathSum(t, target)) == sorted(p for p in paths if sum(p) == target)


def _distinct_brute(s, t):
    from functools import lru_cache

    @lru_cache(None)
    def f(i, j):
        if j == len(t):
            return 1
        if i == len(s):
            return 0
        r = f(i + 1, j)
        if s[i] == t[j]:
            r += f(i + 1, j + 1)
        return r

    return f(0, 0)


def test_115_distinct_subsequences():
    s = _sol("115-distinct-subsequences", "distinct-subsequences")
    assert s.numDistinct("rabbbit", "rabbit") == 3
    assert s.numDistinct("babgbag", "bag") == 5
    assert s.numDistinct("a", "aa") == 0
    assert s.numDistinct("aaaa", "a") == 4
    rng = random.Random(115)
    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 12)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(1, 5)))
        assert s.numDistinct(a, b) == _distinct_brute(a, b)


def test_116_populate_next_pointers():
    s = load_solution("116-populating-next-right-pointers-in-each-node/populating-next-right-pointers-in-each-node.py")
    assert s.connect(None) is None
    for depth in range(1, 8):
        counter = [0]

        def mk(d):
            if d == 0:
                return None
            counter[0] += 1
            n = _N(counter[0])
            n.left, n.right = mk(d - 1), mk(d - 1)
            return n

        root = mk(depth)
        assert s.connect(root) is root
        level = [root]
        while level:
            for i, n in enumerate(level):
                assert n.next is (level[i + 1] if i + 1 < len(level) else None)
            level = [c for n in level for c in (n.left, n.right) if c]


def test_120_triangle():
    s = _sol("120-triangle", "triangle")
    tri = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]
    assert s.minimumTotal(tri) == 11
    assert tri == [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]  # input untouched
    assert s.minimumTotal([[-10]]) == -10
    rng = random.Random(120)
    for _ in range(100):
        n = rng.randint(1, 8)
        tri = [[rng.randint(-20, 20) for _ in range(i + 1)] for i in range(n)]

        def brute(r, c):
            if r == n - 1:
                return tri[r][c]
            return tri[r][c] + min(brute(r + 1, c), brute(r + 1, c + 1))

        assert s.minimumTotal(tri) == brute(0, 0)


def test_123_best_time_stock_iii():
    s = _sol("123-best-time-to-buy-and-sell-stock-iii", "best-time-to-buy-and-sell-stock-iii")
    assert s.maxProfit([3, 3, 5, 0, 0, 3, 1, 4]) == 6
    assert s.maxProfit([1, 2, 3, 4, 5]) == 4
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    assert s.maxProfit([1]) == 0
    rng = random.Random(123)
    for _ in range(200):
        p = [rng.randint(0, 10) for _ in range(rng.randint(1, 10))]
        n = len(p)

        def best(a, b):
            return max([0] + [p[j] - p[i] for i in range(a, b) for j in range(i + 1, b)])

        exp = max(best(0, k) + best(k, n) for k in range(n + 1))
        assert s.maxProfit(p) == exp
