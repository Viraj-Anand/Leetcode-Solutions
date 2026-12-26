import heapq
import itertools
import random

from helpers import build_tree, inorder, load_solution, tree_to_list


def test_letter_combinations():
    sol = load_solution("17-letter-combinations-of-a-phone-number/letter-combinations-of-a-phone-number.py")
    assert sorted(sol.letterCombinations("23")) == sorted(["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"])
    assert sol.letterCombinations("") == []
    assert sorted(sol.letterCombinations("2")) == ["a", "b", "c"]
    assert len(sol.letterCombinations("7979")) == 4 ** 4
    expected = ["".join(p) for p in itertools.product("pqrs", "tuv")]
    assert sorted(sol.letterCombinations("78")) == sorted(expected)


def test_word_search():
    sol = load_solution("79-word-search/word-search.py")

    def grid():
        return [list("ABCE"), list("SFCS"), list("ADEE")]

    assert sol.exist(grid(), "ABCCED") is True
    assert sol.exist(grid(), "SEE") is True
    assert sol.exist(grid(), "ABCB") is False
    assert sol.exist([["a"]], "a") is True
    assert sol.exist([["a"]], "aa") is False  # a cell cannot be reused
    b = grid()
    sol.exist(b, "ABCCED")
    assert b == grid()  # board restored


def test_inorder_traversal():
    sol = load_solution("94-binary-tree-inorder-traversal/binary-tree-inorder-traversal.py")
    assert sol.inorderTraversal(build_tree([1, None, 2, 3])) == [1, 3, 2]
    assert sol.inorderTraversal(build_tree([])) == []
    assert sol.inorderTraversal(build_tree([1])) == [1]
    t = build_tree([4, 2, 6, 1, 3, 5, 7])
    assert sol.inorderTraversal(t) == [1, 2, 3, 4, 5, 6, 7]
    assert sol.inorderTraversal(t) == inorder(t)


def test_lru_cache():
    c = load_solution("146-lru-cache/lru-cache.py", 2, class_name="LRUCache")
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)  # evicts 2
    assert c.get(2) == -1
    c.put(4, 4)  # evicts 1
    assert c.get(1) == -1
    assert c.get(3) == 3
    assert c.get(4) == 4
    c.put(3, 30)  # update, no eviction
    assert c.get(3) == 30 and c.get(4) == 4


def test_lru_cache_capacity_one():
    c = load_solution("146-lru-cache/lru-cache.py", 1, class_name="LRUCache")
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == -1
    assert c.get(2) == 2


def test_min_stack():
    s = load_solution("155-min-stack/min-stack.py", class_name="MinStack")
    s.push(-2)
    s.push(0)
    s.push(-3)
    assert s.getMin() == -3
    s.pop()
    assert s.top() == 0
    assert s.getMin() == -2
    s.push(-2)  # duplicate minimum survives one pop
    s.pop()
    assert s.getMin() == -2


def test_kth_largest():
    sol = load_solution("215-kth-largest-element-in-an-array/kth-largest-element-in-an-array.py")
    assert sol.findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5
    assert sol.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert sol.findKthLargest([1], 1) == 1
    rng = random.Random(1)
    for _ in range(100):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(1, 15))]
        k = rng.randint(1, len(nums))
        assert sol.findKthLargest(list(nums), k) == sorted(nums, reverse=True)[k - 1]
        assert sol.findKthLargest(list(nums), k) == heapq.nlargest(k, nums)[-1]


def test_counting_bits():
    sol = load_solution("338-counting-bits/counting-bits.py")
    assert sol.countBits(0) == [0]
    assert sol.countBits(2) == [0, 1, 1]
    assert sol.countBits(5) == [0, 1, 1, 2, 1, 2]
    assert sol.countBits(1000) == [bin(i).count("1") for i in range(1001)]


def test_delete_node_in_bst():
    sol = load_solution("450-delete-node-in-a-bst/delete-node-in-a-bst.py")
    vals = [5, 3, 6, 2, 4, None, 7]
    assert tree_to_list(sol.deleteNode(build_tree(vals), 3)) in ([5, 4, 6, 2, None, None, 7], [5, 2, 6, None, 4, None, 7])
    assert tree_to_list(sol.deleteNode(build_tree(vals), 0)) == vals
    assert sol.deleteNode(build_tree([]), 0) is None
    assert sol.deleteNode(build_tree([1]), 1) is None
    for key in [2, 3, 4, 5, 6, 7]:  # leaf, one child, two children, root
        out = sol.deleteNode(build_tree(vals), key)
        assert inorder(out) == [v for v in [2, 3, 4, 5, 6, 7] if v != key]
