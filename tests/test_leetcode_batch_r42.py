import random
from collections import deque
from itertools import combinations

from helpers import (
    TreeNode,
    build_list,
    build_tree,
    inorder,
    list_to_values,
    load_solution,
    preorder,
    tree_to_list,
)


def _p(folder):
    return f"{folder}/{folder.split('-', 1)[1]}.py"


# ---- 433 minimum genetic mutation ----
def _min_mut_ref(start, end, bank):
    dist = {start: 0}
    q = deque([start])
    bank = set(bank)
    while q:
        g = q.popleft()
        for h in bank:
            if h not in dist and sum(a != b for a, b in zip(g, h)) == 1:
                dist[h] = dist[g] + 1
                q.append(h)
    return dist.get(end, -1) if end in bank or end == start else -1


def test_433_examples():
    sol = load_solution(_p("433-minimum-genetic-mutation"))
    assert sol.minMutation("AACCGGTT", "AACCGGTA", ["AACCGGTA"]) == 1
    assert sol.minMutation("AACCGGTT", "AAACGGTA", ["AACCGGTA", "AACCGCTA", "AAACGGTA"]) == 2
    assert sol.minMutation("AACCGGTT", "AACCGGTA", []) == -1
    assert sol.minMutation("AACCGGTT", "AACCGGTT", []) == 0


def test_433_random():
    sol = load_solution(_p("433-minimum-genetic-mutation"))
    rng = random.Random(433)
    for _ in range(300):
        start = "".join(rng.choice("ACGT") for _ in range(8))
        bank = []
        for _ in range(rng.randint(0, 10)):
            g = list(rng.choice(bank or [start]))
            g[rng.randrange(8)] = rng.choice("ACGT")
            bank.append("".join(g))
        end = rng.choice(bank + [start]) if rng.random() < 0.8 else "".join(rng.choice("ACGT") for _ in range(8))
        assert sol.minMutation(start, end, list(bank)) == _min_mut_ref(start, end, bank)


# ---- 434 number of segments ----
def test_434():
    sol = load_solution(_p("434-number-of-segments-in-a-string"))
    assert sol.countSegments("Hello, my name is John") == 5
    assert sol.countSegments("Hello") == 1
    assert sol.countSegments("") == 0
    assert sol.countSegments("    ") == 0
    rng = random.Random(434)
    for _ in range(300):
        s = "".join(rng.choice("ab  ") for _ in range(rng.randint(0, 20)))
        assert sol.countSegments(s) == len(s.split())


# ---- 440 k-th smallest lexicographical ----
def test_440_examples():
    sol = load_solution(_p("440-k-th-smallest-in-lexicographical-order"))
    assert sol.findKthNumber(13, 2) == 10
    assert sol.findKthNumber(1, 1) == 1
    assert sol.findKthNumber(10**9, 10**9) == 999999999


def test_440_exhaustive():
    sol = load_solution(_p("440-k-th-smallest-in-lexicographical-order"))
    for n in list(range(1, 130)) + [999, 1000, 1001, 2345]:
        order = sorted(range(1, n + 1), key=str)
        for k in range(1, n + 1):
            assert sol.findKthNumber(n, k) == order[k - 1], (n, k)


# ---- 443 string compression ----
def _compress_ref(chars):
    out = []
    i = 0
    while i < len(chars):
        j = i
        while j < len(chars) and chars[j] == chars[i]:
            j += 1
        out.append(chars[i])
        if j - i > 1:
            out.extend(str(j - i))
        i = j
    return out


def test_443():
    sol = load_solution(_p("443-string-compression"))
    chars = list("aabbccc")
    n = sol.compress(chars)
    assert n == 6 and chars[:n] == list("a2b2c3")
    chars = list("a")
    assert sol.compress(chars) == 1 and chars[:1] == ["a"]
    chars = list("a" + "b" * 12)
    n = sol.compress(chars)
    assert n == 4 and chars[:n] == ["a", "b", "1", "2"]
    rng = random.Random(443)
    for _ in range(300):
        chars = [rng.choice("abc") for _ in range(rng.randint(1, 40))]
        chars.sort(key=lambda c: rng.random() if rng.random() < 0.1 else ord(c))
        expected = _compress_ref(chars)
        n = sol.compress(chars)
        assert n == len(expected) and chars[:n] == expected


# ---- 445 add two numbers II ----
def test_445():
    sol = load_solution(_p("445-add-two-numbers-ii"))

    def run(a, b):
        return list_to_values(sol.addTwoNumbers(build_list(a), build_list(b)))

    assert run([7, 2, 4, 3], [5, 6, 4]) == [7, 8, 0, 7]
    assert run([2, 4, 3], [5, 6, 4]) == [8, 0, 7]
    assert run([0], [0]) == [0]
    assert run([9, 9], [1]) == [1, 0, 0]
    rng = random.Random(445)
    for _ in range(300):
        x = rng.randint(0, 10 ** rng.randint(1, 30))
        y = rng.randint(0, 10 ** rng.randint(1, 30))
        assert run([int(c) for c in str(x)], [int(c) for c in str(y)]) == [int(c) for c in str(x + y)]


# ---- 446 arithmetic slices II ----
def _slices_ref(nums):
    total = 0
    n = len(nums)
    for r in range(3, n + 1):
        for idx in combinations(range(n), r):
            vals = [nums[i] for i in idx]
            if len({b - a for a, b in zip(vals, vals[1:])}) == 1:
                total += 1
    return total


def test_446():
    sol = load_solution(_p("446-arithmetic-slices-ii-subsequence"))
    assert sol.numberOfArithmeticSlices([2, 4, 6, 8, 10]) == 7
    assert sol.numberOfArithmeticSlices([7, 7, 7, 7, 7]) == 16
    assert sol.numberOfArithmeticSlices([1]) == 0
    assert sol.numberOfArithmeticSlices([2**31 - 1, -(2**31), 2**31 - 1]) == 0
    rng = random.Random(446)
    for _ in range(200):
        nums = [rng.randint(-4, 6) for _ in range(rng.randint(1, 10))]
        assert sol.numberOfArithmeticSlices(nums) == _slices_ref(nums)


# ---- 447 number of boomerangs ----
def test_447():
    sol = load_solution(_p("447-number-of-boomerangs"))
    assert sol.numberOfBoomerangs([[0, 0], [1, 0], [2, 0]]) == 2
    assert sol.numberOfBoomerangs([[1, 1], [2, 2], [3, 3]]) == 2
    assert sol.numberOfBoomerangs([[1, 1]]) == 0
    rng = random.Random(447)
    for _ in range(200):
        pts = list({(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(rng.randint(1, 12))})
        d = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2  # noqa: E731
        brute = sum(
            1 for i in pts for j in pts for k in pts if j != i and k != i and j != k and d(i, j) == d(i, k)
        )
        assert sol.numberOfBoomerangs([list(p) for p in pts]) == brute


# ---- 449 serialize / deserialize BST ----
def _bst_insert(root, v):
    if root is None:
        return TreeNode(v)
    cur = root
    while True:
        if v < cur.val:
            if cur.left is None:
                cur.left = TreeNode(v)
                return root
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = TreeNode(v)
                return root
            cur = cur.right


def test_449():
    codec = load_solution(_p("449-serialize-and-deserialize-bst"), class_name="Codec")
    assert codec.deserialize(codec.serialize(None)) is None
    root = build_tree([2, 1, 3])
    assert tree_to_list(codec.deserialize(codec.serialize(root))) == [2, 1, 3]
    rng = random.Random(449)
    for _ in range(200):
        root = None
        for v in rng.sample(range(0, 200), rng.randint(1, 40)):
            root = _bst_insert(root, v)
        data = codec.serialize(root)
        out = codec.deserialize(data)
        assert preorder(out) == preorder(root)
        assert inorder(out) == inorder(root)
        assert tree_to_list(out) == tree_to_list(root)
        assert len(data.split()) == len(preorder(root))


def test_449_skewed_deep():
    codec = load_solution(_p("449-serialize-and-deserialize-bst"), class_name="Codec")
    root = None
    cur = None
    for v in range(5000):
        node = TreeNode(v)
        if root is None:
            root = cur = node
        else:
            cur.right = node
            cur = node
    out = codec.deserialize(codec.serialize(root))
    assert preorder(out) == list(range(5000))

