import itertools
import random

from helpers import TreeNode, build_tree, load_solution


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


class NNode:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children


def test_561_array_partition():
    s = _sol("561-array-partition", "array-partition")
    assert s.arrayPairSum([1, 4, 3, 2]) == 4
    assert s.arrayPairSum([6, 2, 6, 5, 1, 2]) == 9
    assert s.arrayPairSum([-5, -1]) == -5
    rng = random.Random(561)
    for _ in range(200):
        n = rng.randint(1, 3)
        nums = [rng.randint(-10, 10) for _ in range(2 * n)]
        best = max(
            sum(min(p[i], p[i + 1]) for i in range(0, 2 * n, 2))
            for p in itertools.permutations(nums)
        )
        assert s.arrayPairSum(nums) == best


def _tilt_ref(node):
    total = 0

    def go(n):
        nonlocal total
        if n is None:
            return 0
        a, b = go(n.left), go(n.right)
        total += abs(a - b)
        return a + b + n.val

    go(node)
    return total


def test_563_binary_tree_tilt():
    s = _sol("563-binary-tree-tilt", "binary-tree-tilt")
    assert s.findTilt(None) == 0
    assert s.findTilt(build_tree([1, 2, 3])) == 1
    assert s.findTilt(build_tree([4, 2, 9, 3, 5, None, 7])) == 15
    assert s.findTilt(build_tree([21, 7, 14, 1, 1, 2, 2, 3, 3])) == 9
    rng = random.Random(563)
    for _ in range(100):
        vals = [rng.randint(-5, 5) for _ in range(rng.randint(1, 20))]
        root = build_tree(vals)
        assert s.findTilt(root) == _tilt_ref(root)


def test_563_binary_tree_tilt_deep():
    s = _sol("563-binary-tree-tilt", "binary-tree-tilt")
    root = TreeNode(1)
    cur = root
    for _ in range(1500):
        cur.left = TreeNode(1)
        cur = cur.left
    # Node at depth d has subtree sum (1500 - d + 1) and an empty right side.
    assert s.findTilt(root) == _tilt_ref_iter_sum(1501)


def _tilt_ref_iter_sum(n):
    # Chain of n ones: node with k nodes below has tilt k; k = 0..n-1.
    return sum(range(n))


def test_565_array_nesting():
    s = _sol("565-array-nesting", "array-nesting")
    assert s.arrayNesting([5, 4, 0, 3, 1, 6, 2]) == 4
    assert s.arrayNesting([0, 1, 2]) == 1
    assert s.arrayNesting([0]) == 1
    rng = random.Random(565)
    for _ in range(100):
        n = rng.randint(1, 12)
        nums = list(range(n))
        rng.shuffle(nums)
        best = 0
        for k in range(n):
            seen, i = set(), k
            while i not in seen:
                seen.add(i)
                i = nums[i]
            best = max(best, len(seen))
        assert s.arrayNesting(nums) == best


def test_566_reshape_the_matrix():
    s = _sol("566-reshape-the-matrix", "reshape-the-matrix")
    assert s.matrixReshape([[1, 2], [3, 4]], 1, 4) == [[1, 2, 3, 4]]
    assert s.matrixReshape([[1, 2], [3, 4]], 2, 4) == [[1, 2], [3, 4]]
    assert s.matrixReshape([[1, 2, 3, 4]], 2, 2) == [[1, 2], [3, 4]]
    assert s.matrixReshape([[1, 2], [3, 4], [5, 6]], 2, 3) == [[1, 2, 3], [4, 5, 6]]


def test_575_distribute_candies():
    s = _sol("575-distribute-candies", "distribute-candies")
    assert s.distributeCandies([1, 1, 2, 2, 3, 3]) == 3
    assert s.distributeCandies([1, 1, 2, 3]) == 2
    assert s.distributeCandies([6, 6, 6, 6]) == 1
    rng = random.Random(575)
    for _ in range(100):
        n = 2 * rng.randint(1, 5)
        c = [rng.randint(0, 5) for _ in range(n)]
        best = max(len(set(sub)) for sub in itertools.combinations(c, n // 2))
        assert s.distributeCandies(c) == best


def _paths_ref(m, n, k, r, c):
    from functools import lru_cache

    @lru_cache(None)
    def f(r, c, k):
        if not (0 <= r < m and 0 <= c < n):
            return 1
        if k == 0:
            return 0
        return sum(f(r + a, c + b, k - 1) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))

    return f(r, c, k) % (10**9 + 7)


def test_576_out_of_boundary_paths():
    s = _sol("576-out-of-boundary-paths", "out-of-boundary-paths")
    assert s.findPaths(2, 2, 2, 0, 0) == 6
    assert s.findPaths(1, 3, 3, 0, 1) == 12
    assert s.findPaths(3, 3, 0, 1, 1) == 0
    assert s.findPaths(1, 1, 1, 0, 0) == 4
    rng = random.Random(576)
    for _ in range(40):
        m, n, k = rng.randint(1, 5), rng.randint(1, 5), rng.randint(0, 8)
        r, c = rng.randrange(m), rng.randrange(n)
        assert s.findPaths(m, n, k, r, c) == _paths_ref(m, n, k, r, c)
    assert s.findPaths(50, 50, 50, 25, 25) == _paths_ref(50, 50, 50, 25, 25)


def _nary(spec):
    # spec: (val, [child specs]) or None
    if spec is None:
        return None
    val, kids = spec
    return NNode(val, [_nary(k) for k in kids])


def _pre(spec):
    return [spec[0]] + [x for k in spec[1] for x in _pre(k)]


def _post(spec):
    return [x for k in spec[1] for x in _post(k)] + [spec[0]]


def _rand_spec(rng, budget):
    counter = [0]

    def go(depth):
        counter[0] += 1
        v = counter[0]
        kids = []
        if depth < 4:
            for _ in range(rng.randint(0, 3)):
                if counter[0] < budget:
                    kids.append(go(depth + 1))
        return (v, kids)

    return go(0)


def test_589_n_ary_tree_preorder_traversal():
    s = _sol("589-n-ary-tree-preorder-traversal", "n-ary-tree-preorder-traversal")
    assert s.preorder(None) == []
    ex = (1, [(3, [(5, []), (6, [])]), (2, []), (4, [])])
    assert s.preorder(_nary(ex)) == [1, 3, 5, 6, 2, 4]
    assert s.preorder(NNode(7, None)) == [7]
    rng = random.Random(589)
    for _ in range(100):
        spec = _rand_spec(rng, 30)
        assert s.preorder(_nary(spec)) == _pre(spec)


def test_589_n_ary_tree_preorder_traversal_deep():
    s = _sol("589-n-ary-tree-preorder-traversal", "n-ary-tree-preorder-traversal")
    root = NNode(0, [])
    cur = root
    for i in range(1, 1500):
        nxt = NNode(i, [])
        cur.children.append(nxt)
        cur = nxt
    assert s.preorder(root) == list(range(1500))


def test_590_n_ary_tree_postorder_traversal():
    s = _sol("590-n-ary-tree-postorder-traversal", "n-ary-tree-postorder-traversal")
    assert s.postorder(None) == []
    ex = (1, [(3, [(5, []), (6, [])]), (2, []), (4, [])])
    assert s.postorder(_nary(ex)) == [5, 6, 3, 2, 4, 1]
    assert s.postorder(NNode(7, None)) == [7]
    rng = random.Random(590)
    for _ in range(100):
        spec = _rand_spec(rng, 30)
        assert s.postorder(_nary(spec)) == _post(spec)


def test_590_n_ary_tree_postorder_traversal_deep():
    s = _sol("590-n-ary-tree-postorder-traversal", "n-ary-tree-postorder-traversal")
    root = NNode(0, [])
    cur = root
    for i in range(1, 1500):
        nxt = NNode(i, [])
        cur.children.append(nxt)
        cur = nxt
    assert s.postorder(root) == list(range(1499, -1, -1))
