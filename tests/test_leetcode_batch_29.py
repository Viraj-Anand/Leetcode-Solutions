import random
from collections import Counter

from helpers import ListNode, Node, build_tree, list_nodes, load_solution, preorder


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def _tree_node(val, left=None, right=None):
    n = Node(val)
    n.left, n.right, n.next = left, right, None
    return n


def _build_next_tree(values):
    """Level-order list (None = missing) -> tree of Node with left/right/next."""
    t = build_tree(values)
    if t is None:
        return None

    def conv(x):
        return None if x is None else _tree_node(x.val, conv(x.left), conv(x.right))

    return conv(t)


def _levels_via_next(root):
    out = []
    head = root
    while head:
        row, cur, nxt = [], head, None
        while cur:
            row.append(cur.val)
            nxt = nxt or cur.left or cur.right
            cur = cur.next
        out.append(row)
        head = nxt
    return out


def test_117_connect_irregular_tree():
    s = _sol("117-populating-next-right-pointers-in-each-node-ii",
             "populating-next-right-pointers-in-each-node-ii")
    root = s.connect(_build_next_tree([1, 2, 3, 4, 5, None, 7]))
    assert _levels_via_next(root) == [[1], [2, 3], [4, 5, 7]]
    assert root.left.right.next.val == 7 and root.right.next is None
    assert s.connect(None) is None
    # gap in the middle of a level
    root = s.connect(_build_next_tree([1, 2, 3, 4, None, None, 5]))
    assert _levels_via_next(root) == [[1], [2, 3], [4, 5]]


def test_127_word_ladder():
    s = _sol("127-word-ladder", "word-ladder")
    assert s.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    assert s.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    assert s.ladderLength("a", "c", ["a", "b", "c"]) == 2
    assert s.ladderLength("hot", "dog", ["hot", "dog"]) == 0


def test_129_sum_numbers():
    s = _sol("129-sum-root-to-leaf-numbers", "sum-root-to-leaf-numbers")
    assert s.sumNumbers(build_tree([1, 2, 3])) == 25
    assert s.sumNumbers(build_tree([4, 9, 0, 5, 1])) == 1026
    assert s.sumNumbers(build_tree([7])) == 7
    assert s.sumNumbers(build_tree([1, 0])) == 10  # a node with one child is not a leaf


def test_131_palindrome_partitioning():
    s = _sol("131-palindrome-partitioning", "palindrome-partitioning")
    assert sorted(s.partition("aab")) == [["a", "a", "b"], ["aa", "b"]]
    assert s.partition("a") == [["a"]]
    res = s.partition("aaaa")
    assert len(res) == 8 and all("".join(p) == "aaaa" for p in res)
    assert len(s.partition("abc")) == 1


def _candy_brute(r):
    n = len(r)
    c = [1] * n
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in (i - 1, i + 1):
                if 0 <= j < n and r[i] > r[j] and c[i] <= c[j]:
                    c[i] = c[j] + 1
                    changed = True
    return sum(c)


def test_135_candy():
    s = _sol("135-candy", "candy")
    assert s.candy([1, 0, 2]) == 5
    assert s.candy([1, 2, 2]) == 4
    assert s.candy([5]) == 1
    rng = random.Random(135)
    for _ in range(200):
        r = [rng.randint(0, 5) for _ in range(rng.randint(1, 12))]
        assert s.candy(r) == _candy_brute(r)


def test_137_single_number_ii():
    s = _sol("137-single-number-ii", "single-number-ii")
    assert s.singleNumber([2, 2, 3, 2]) == 3
    assert s.singleNumber([0, 1, 0, 1, 0, 1, 99]) == 99
    assert s.singleNumber([-2, -2, 1, 1, 4, 1, 4, 4, -4, -2]) == -4
    rng = random.Random(137)
    for _ in range(100):
        vals = rng.sample(range(-(2 ** 31), 2 ** 31), rng.randint(1, 6))
        single, rest = vals[0], vals[1:]
        nums = [single] + rest * 3
        rng.shuffle(nums)
        assert s.singleNumber(nums) == single


def _build_random_list(pairs):
    """pairs: [[val, random_index_or_None], ...] -> head."""
    nodes = []
    for v, _ in pairs:
        n = Node(v)
        n.next = n.random = None
        nodes.append(n)
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = None if r is None else nodes[r]
    return nodes[0] if nodes else None


def _serialize(head):
    nodes = list_nodes(head)
    idx = {id(n): i for i, n in enumerate(nodes)}
    return [[n.val, None if n.random is None else idx[id(n.random)]] for n in nodes]


def test_138_copy_random_list():
    s = _sol("138-copy-list-with-random-pointer", "copy-list-with-random-pointer")
    assert s.copyRandomList(None) is None
    for pairs in ([[7, None], [13, 0], [11, 4], [10, 2], [1, 0]], [[1, 1], [2, 1]], [[3, 0]]):
        head = _build_random_list(pairs)
        copy = s.copyRandomList(head)
        assert _serialize(copy) == pairs
        orig_ids = {id(n) for n in list_nodes(head)}
        assert all(id(n) not in orig_ids for n in list_nodes(copy))
        assert all(n.random is None or id(n.random) not in orig_ids for n in list_nodes(copy))
        assert _serialize(head) == pairs  # original untouched


def test_144_preorder():
    s = _sol("144-binary-tree-preorder-traversal", "binary-tree-preorder-traversal")
    assert s.preorderTraversal(build_tree([1, None, 2, 3])) == [1, 2, 3]
    assert s.preorderTraversal(None) == []
    assert s.preorderTraversal(build_tree([1])) == [1]
    t = build_tree([1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9])
    assert s.preorderTraversal(t) == preorder(t) == [1, 2, 4, 5, 6, 7, 3, 8, 9]
    deep = None
    for v in range(5000):  # deep chain: must not hit the recursion limit
        deep = type(t)(v, left=deep)
    assert len(s.preorderTraversal(deep)) == 5000
