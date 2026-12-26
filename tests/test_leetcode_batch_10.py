import random

from helpers import TreeNode, build_tree, load_solution, tree_to_list


def _same(a, b):
    stack = [(a, b)]
    while stack:
        x, y = stack.pop()
        if x is None or y is None:
            if x is not y:
                return False
            continue
        if x.val != y.val:
            return False
        stack.append((x.left, y.left))
        stack.append((x.right, y.right))
    return True


def _random_tree(rng, n):
    if n == 0:
        return None
    nodes = [TreeNode(rng.randint(-1000, 1000)) for _ in range(n)]
    for i in range(1, n):
        parent = nodes[rng.randrange(i)]
        side = "left" if rng.random() < 0.5 else "right"
        if getattr(parent, side) is None:
            setattr(parent, side, nodes[i])
        else:
            other = "right" if side == "left" else "left"
            if getattr(parent, other) is None:
                setattr(parent, other, nodes[i])
            else:
                # parent is full: attach under the leftmost free slot found by walking down
                cur = parent
                while cur.left is not None and cur.right is not None:
                    cur = cur.left
                if cur.left is None:
                    cur.left = nodes[i]
                else:
                    cur.right = nodes[i]
    return nodes[0]


def test_serialize_deserialize_binary_tree():
    codec = load_solution(
        "297-serialize-and-deserialize-binary-tree/serialize-and-deserialize-binary-tree.py",
        class_name="Codec",
    )
    assert codec.deserialize(codec.serialize(None)) is None
    for vals in ([1], [1, 2, 3, None, None, 4, 5], [1, None, 2, None, 3], [-1000, 1000, None, 0],
                 [1, 2, None, 3, None, 4]):
        root = build_tree(vals)
        out = codec.deserialize(codec.serialize(root))
        assert _same(root, out)
        assert tree_to_list(out) == tree_to_list(root)
    rng = random.Random(297)
    for _ in range(100):
        root = _random_tree(rng, rng.randint(0, 40))
        assert _same(root, codec.deserialize(codec.serialize(root)))
    # deep skewed tree must not hit the recursion limit
    root = cur = TreeNode(0)
    for i in range(1, 5000):
        cur.right = TreeNode(i)
        cur = cur.right
    assert _same(root, codec.deserialize(codec.serialize(root)))


def _right_view_ref(root):
    levels = {}

    def walk(node, d):
        if node is None:
            return
        levels[d] = node.val  # later visits in preorder-left-first overwrite => rightmost
        walk(node.left, d + 1)
        walk(node.right, d + 1)

    walk(root, 0)
    return [levels[d] for d in sorted(levels)]


def test_binary_tree_right_side_view():
    sol = load_solution("199-binary-tree-right-side-view/binary-tree-right-side-view.py")
    assert sol.rightSideView(None) == []
    assert sol.rightSideView(build_tree([1])) == [1]
    assert sol.rightSideView(build_tree([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert sol.rightSideView(build_tree([1, None, 3])) == [1, 3]
    # left-only deep branch is visible when the right side is shorter
    assert sol.rightSideView(build_tree([1, 2, 3, 4])) == [1, 3, 4]
    rng = random.Random(199)
    for _ in range(100):
        root = _random_tree(rng, rng.randint(1, 40))
        assert sol.rightSideView(root) == _right_view_ref(root)


def test_multiply_strings():
    sol = load_solution("43-multiply-strings/multiply-strings.py")
    assert sol.multiply("2", "3") == "6"
    assert sol.multiply("123", "456") == "56088"
    assert sol.multiply("0", "12345") == "0"
    assert sol.multiply("99999", "0") == "0"
    assert sol.multiply("1", "1") == "1"
    assert sol.multiply("999", "999") == "998001"
    rng = random.Random(43)
    for _ in range(300):
        a = rng.randint(0, 10 ** rng.randint(1, 60))
        b = rng.randint(0, 10 ** rng.randint(1, 60))
        assert sol.multiply(str(a), str(b)) == str(a * b)


def test_rotate_image():
    sol = load_solution("48-rotate-image/rotate-image.py")
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert sol.rotate(m) is None
    assert m == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    m = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    sol.rotate(m)
    assert m == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
    m = [[1]]
    sol.rotate(m)
    assert m == [[1]]
    m = [[1, 2], [3, 4]]
    sol.rotate(m)
    assert m == [[3, 1], [4, 2]]
    rng = random.Random(48)
    for _ in range(50):
        n = rng.randint(1, 12)
        g = [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(n)]
        expected = [[g[n - 1 - r][c] for r in range(n)] for c in range(n)]
        sol.rotate(g)
        assert g == expected


def test_minimum_path_sum():
    sol = load_solution("64-minimum-path-sum/minimum-path-sum.py")
    assert sol.minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert sol.minPathSum([[1, 2, 3], [4, 5, 6]]) == 12
    assert sol.minPathSum([[5]]) == 5
    assert sol.minPathSum([[1, 2, 3]]) == 6
    assert sol.minPathSum([[1], [2], [3]]) == 6
    rng = random.Random(64)
    for _ in range(100):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        g = [[rng.randint(0, 20) for _ in range(n)] for _ in range(m)]

        def best(i, j):
            if i == m - 1 and j == n - 1:
                return g[i][j]
            opts = []
            if i + 1 < m:
                opts.append(best(i + 1, j))
            if j + 1 < n:
                opts.append(best(i, j + 1))
            return g[i][j] + min(opts)

        assert sol.minPathSum(g) == best(0, 0)


def test_edit_distance():
    sol = load_solution("72-edit-distance/edit-distance.py")
    assert sol.minDistance("horse", "ros") == 3
    assert sol.minDistance("intention", "execution") == 5
    assert sol.minDistance("", "") == 0
    assert sol.minDistance("", "abc") == 3
    assert sol.minDistance("abc", "") == 3
    assert sol.minDistance("same", "same") == 0
    assert sol.minDistance("a", "b") == 1
    rng = random.Random(72)
    for _ in range(150):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))

        # independent full-table reference
        t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
        for i in range(len(a) + 1):
            t[i][0] = i
        for j in range(len(b) + 1):
            t[0][j] = j
        for i in range(1, len(a) + 1):
            for j in range(1, len(b) + 1):
                t[i][j] = min(t[i - 1][j] + 1, t[i][j - 1] + 1,
                              t[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
        assert sol.minDistance(a, b) == t[-1][-1]
        assert sol.minDistance(a, b) == sol.minDistance(b, a)


def test_maximum_product_subarray():
    sol = load_solution("152-maximum-product-subarray/maximum-product-subarray.py")
    assert sol.maxProduct([2, 3, -2, 4]) == 6
    assert sol.maxProduct([-2, 0, -1]) == 0
    assert sol.maxProduct([-2]) == -2
    assert sol.maxProduct([-2, 3, -4]) == 24
    assert sol.maxProduct([0, 2]) == 2
    assert sol.maxProduct([-1, -1]) == 1
    assert sol.maxProduct([3, -1, 4]) == 4
    rng = random.Random(152)
    for _ in range(300):
        nums = [rng.randint(-4, 4) for _ in range(rng.randint(1, 10))]
        best = None
        for i in range(len(nums)):
            p = 1
            for j in range(i, len(nums)):
                p *= nums[j]
                best = p if best is None else max(best, p)
        assert sol.maxProduct(nums) == best
