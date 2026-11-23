import random

from helpers import (build_graph, build_tree, chain_tree, graph_to_adj, inorder,
                     load_solution, preorder, tree_to_list, TreeNode)

SAME_TREE = "100-same-tree/same-tree.py"
LEVEL_ORDER = "102-binary-tree-level-order-traversal/binary-tree-level-order-traversal.py"
MAX_DEPTH = "104-maximum-depth-of-binary-tree/maximum-depth-of-binary-tree.py"
BUILD_TREE = "105-construct-binary-tree-from-preorder-and-inorder-traversal/construct-binary-tree-from-preorder-and-inorder-traversal.py"
MIN_DEPTH = "111-minimum-depth-of-binary-tree/minimum-depth-of-binary-tree.py"
MAX_PATH = "124-binary-tree-maximum-path-sum/binary-tree-maximum-path-sum.py"
CLONE = "133-clone-graph/clone-graph.py"


def random_tree(rng, n, low=-9, high=9):
    """Random binary tree with n nodes (values drawn from [low, high])."""
    if n == 0:
        return None
    root = TreeNode(rng.randint(low, high))
    slots = [root]
    for _ in range(n - 1):
        parent = rng.choice(slots)
        child = TreeNode(rng.randint(low, high))
        if parent.left is None and (parent.right is not None or rng.random() < 0.5):
            parent.left = child
        else:
            parent.right = child
        slots.append(child)
    return root


# ---------- 100. Same Tree ----------

def test_same_tree_examples():
    s = load_solution(SAME_TREE)
    assert s.isSameTree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) is True
    assert s.isSameTree(build_tree([1, 2]), build_tree([1, None, 2])) is False
    assert s.isSameTree(build_tree([1, 2, 1]), build_tree([1, 1, 2])) is False
    assert s.isSameTree(None, None) is True
    assert s.isSameTree(TreeNode(1), None) is False


def test_same_tree_deep_chain():
    s = load_solution(SAME_TREE)
    assert s.isSameTree(chain_tree(list(range(5000))), chain_tree(list(range(5000)))) is True
    assert s.isSameTree(chain_tree(list(range(5000))),
                        chain_tree(list(range(4999)) + [-1])) is False


# ---------- 102. Binary Tree Level Order Traversal ----------

def test_level_order_examples():
    s = load_solution(LEVEL_ORDER)
    assert s.levelOrder(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert s.levelOrder(build_tree([1])) == [[1]]
    assert s.levelOrder(build_tree([])) == []


# ---------- 104. Maximum Depth of Binary Tree ----------

def test_max_depth_examples():
    s = load_solution(MAX_DEPTH)
    assert s.maxDepth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert s.maxDepth(build_tree([1, None, 2])) == 2
    assert s.maxDepth(None) == 0


def test_max_depth_deep_chain():
    s = load_solution(MAX_DEPTH)
    assert s.maxDepth(chain_tree(list(range(10000)))) == 10000


# ---------- 105. Construct Binary Tree from Preorder and Inorder ----------

def test_build_tree_example():
    s = load_solution(BUILD_TREE)
    root = s.buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert tree_to_list(root) == [3, 9, 20, None, None, 15, 7]
    assert tree_to_list(s.buildTree([-1], [-1])) == [-1]
    assert s.buildTree([], []) is None


def test_build_tree_round_trip_random():
    s = load_solution(BUILD_TREE)
    rng = random.Random(6)
    for _ in range(300):
        n = rng.randint(1, 30)
        values = rng.sample(range(-100, 100), n)  # unique values, as the problem requires
        original = random_tree(rng, n, low=0, high=0)
        # Assign unique values to the random shape.
        for node, v in zip(_iter_nodes(original), values):
            node.val = v
        rebuilt = s.buildTree(preorder(original), inorder(original))
        assert tree_to_list(rebuilt) == tree_to_list(original)


def test_build_tree_deep_left_skew():
    s = load_solution(BUILD_TREE)
    n = 3000  # deeper than Python's default recursion limit
    values = list(range(n))
    root = s.buildTree(values, list(reversed(values)))
    depth, node = 0, root
    while node is not None:
        depth += 1
        node = node.left
    assert depth == n


def _iter_nodes(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node)
        for child in (node.left, node.right):
            if child is not None:
                stack.append(child)
    return out


# ---------- 111. Minimum Depth of Binary Tree ----------

def test_min_depth_examples():
    s = load_solution(MIN_DEPTH)
    assert s.minDepth(build_tree([3, 9, 20, None, None, 15, 7])) == 2
    assert s.minDepth(build_tree([2, None, 3, None, 4, None, 5, None, 6])) == 5
    assert s.minDepth(build_tree([1])) == 1
    assert s.minDepth(build_tree([1, 2])) == 2  # a single child does not make a leaf
    assert s.minDepth(None) == 0


def test_min_depth_random_against_reference():
    s = load_solution(MIN_DEPTH)
    rng = random.Random(7)

    def reference(node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        depths = [reference(c) for c in (node.left, node.right) if c is not None]
        return 1 + min(depths)

    for _ in range(300):
        root = random_tree(rng, rng.randint(1, 15))
        assert s.minDepth(root) == reference(root)


# ---------- 124. Binary Tree Maximum Path Sum ----------

def test_max_path_sum_examples():
    s = load_solution(MAX_PATH)
    assert s.maxPathSum(build_tree([1, 2, 3])) == 6
    assert s.maxPathSum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42
    assert s.maxPathSum(build_tree([-3])) == -3
    assert s.maxPathSum(build_tree([1, -2, 3])) == 4
    assert s.maxPathSum(build_tree([2, -1])) == 2


def test_max_path_sum_random_against_reference():
    s = load_solution(MAX_PATH)
    rng = random.Random(8)

    def reference(root):
        best = [float("-inf")]

        def down(node):
            if node is None:
                return 0
            left = max(down(node.left), 0)
            right = max(down(node.right), 0)
            best[0] = max(best[0], node.val + left + right)
            return node.val + max(left, right)

        down(root)
        return best[0]

    for _ in range(400):
        root = random_tree(rng, rng.randint(1, 12), low=-10, high=10)
        assert s.maxPathSum(root) == reference(root)


def test_max_path_sum_deep_chain():
    s = load_solution(MAX_PATH)
    assert s.maxPathSum(chain_tree([1] * 5000)) == 5000


# ---------- 133. Clone Graph ----------

def test_clone_graph_examples():
    s = load_solution(CLONE)
    adj = [[2, 4], [1, 3], [2, 4], [1, 3]]
    original = build_graph(adj)
    clone = s.cloneGraph(original)
    assert graph_to_adj(clone) == adj
    original_ids = {id(n) for n in _graph_nodes(original)}
    assert all(id(n) not in original_ids for n in _graph_nodes(clone))


def test_clone_graph_edge_cases():
    s = load_solution(CLONE)
    assert s.cloneGraph(None) is None
    single = s.cloneGraph(build_graph([[]]))
    assert graph_to_adj(single) == [[]]


def test_clone_graph_random_undirected():
    s = load_solution(CLONE)
    rng = random.Random(9)
    for _ in range(200):
        n = rng.randint(1, 8)
        adj = [set() for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.4:
                    adj[i].add(j + 1)
                    adj[j].add(i + 1)
        adj = [sorted(x) for x in adj]
        original = build_graph(adj)
        assert graph_to_adj(s.cloneGraph(original)) == graph_to_adj(original)


def _graph_nodes(start):
    seen, stack = {}, [start]
    while stack:
        node = stack.pop()
        if id(node) in seen:
            continue
        seen[id(node)] = node
        stack.extend(node.neighbors)
    return list(seen.values())
