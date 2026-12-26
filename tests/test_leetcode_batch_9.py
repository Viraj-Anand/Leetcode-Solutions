import heapq
import random

from helpers import (TreeNode, build_list, build_tree, list_nodes, list_to_values, load_solution,
                     make_cycle)


def test_merge_two_sorted_lists():
    sol = load_solution("21-merge-two-sorted-lists/merge-two-sorted-lists.py")
    assert list_to_values(sol.mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert sol.mergeTwoLists(None, None) is None
    assert list_to_values(sol.mergeTwoLists(None, build_list([0]))) == [0]
    assert list_to_values(sol.mergeTwoLists(build_list([5]), None)) == [5]
    assert list_to_values(sol.mergeTwoLists(build_list([1, 2]), build_list([3, 4]))) == [1, 2, 3, 4]


def test_merge_k_sorted_lists():
    sol = load_solution("23-merge-k-sorted-lists/merge-k-sorted-lists.py")
    lists = [build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])]
    assert list_to_values(sol.mergeKLists(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert sol.mergeKLists([]) is None
    assert sol.mergeKLists([None]) is None
    assert list_to_values(sol.mergeKLists([None, build_list([1]), None])) == [1]
    rng = random.Random(0)
    for _ in range(50):
        data = [sorted(rng.randint(-20, 20) for _ in range(rng.randint(0, 6))) for _ in range(rng.randint(0, 6))]
        expected = list(heapq.merge(*data))
        assert list_to_values(sol.mergeKLists([build_list(d) for d in data])) == expected


def test_trapping_rain_water():
    sol = load_solution("42-trapping-rain-water/trapping-rain-water.py")
    assert sol.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert sol.trap([4, 2, 0, 3, 2, 5]) == 9
    assert sol.trap([1]) == 0
    assert sol.trap([3, 3, 3]) == 0
    assert sol.trap([1, 2, 3]) == 0
    assert sol.trap([3, 0, 3]) == 3
    rng = random.Random(1)
    for _ in range(100):
        h = [rng.randint(0, 6) for _ in range(rng.randint(1, 12))]
        brute = sum(min(max(h[:i + 1]), max(h[i:])) - h[i] for i in range(len(h)))
        assert sol.trap(h) == brute


def test_linked_list_cycle():
    sol = load_solution("141-linked-list-cycle/linked-list-cycle.py")
    assert sol.hasCycle(make_cycle(build_list([3, 2, 0, -4]), 1)) is True
    assert sol.hasCycle(make_cycle(build_list([1, 2]), 0)) is True
    assert sol.hasCycle(make_cycle(build_list([1]), 0)) is True
    assert sol.hasCycle(build_list([1])) is False
    assert sol.hasCycle(build_list([1, 2, 3])) is False
    assert sol.hasCycle(None) is False


def test_trie():
    t = load_solution("208-implement-trie-prefix-tree/implement-trie-prefix-tree.py", class_name="Trie")
    t.insert("apple")
    assert t.search("apple") is True
    assert t.search("app") is False
    assert t.startsWith("app") is True
    t.insert("app")
    assert t.search("app") is True
    assert t.search("apples") is False
    assert t.startsWith("b") is False
    assert t.startsWith("apple") is True


def test_lca_of_binary_tree():
    sol = load_solution("236-lowest-common-ancestor-of-a-binary-tree/lowest-common-ancestor-of-a-binary-tree.py")
    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    by_val = {}
    stack = [root]
    while stack:
        n = stack.pop()
        by_val[n.val] = n
        stack += [c for c in (n.left, n.right) if c]
    assert sol.lowestCommonAncestor(root, by_val[5], by_val[1]).val == 3
    assert sol.lowestCommonAncestor(root, by_val[5], by_val[4]).val == 5
    assert sol.lowestCommonAncestor(root, by_val[7], by_val[4]).val == 2
    assert sol.lowestCommonAncestor(root, by_val[6], by_val[8]).val == 3
    two = build_tree([1, 2])
    assert sol.lowestCommonAncestor(two, two, two.left).val == 1
    # deep chain: no recursion limit issues
    chain = TreeNode(0)
    cur = chain
    for i in range(1, 5000):
        cur.left = TreeNode(i)
        cur = cur.left
    assert sol.lowestCommonAncestor(chain, chain.left, cur) is chain.left


def test_find_the_duplicate_number():
    sol = load_solution("287-find-the-duplicate-number/find-the-duplicate-number.py")
    assert sol.findDuplicate([1, 3, 4, 2, 2]) == 2
    assert sol.findDuplicate([3, 1, 3, 4, 2]) == 3
    assert sol.findDuplicate([3, 3, 3, 3, 3]) == 3
    assert sol.findDuplicate([1, 1]) == 1
    nums = [1, 4, 4, 2, 4]
    sol.findDuplicate(nums)
    assert nums == [1, 4, 4, 2, 4]
    rng = random.Random(2)
    for _ in range(100):
        n = rng.randint(1, 15)
        arr = list(range(1, n + 1)) + [rng.randint(1, n)]
        rng.shuffle(arr)
        assert sol.findDuplicate(arr) == next(x for x in arr if arr.count(x) > 1)
