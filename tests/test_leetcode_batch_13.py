import random
from collections import Counter

from helpers import build_list, build_tree, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_intersection_of_two_linked_lists():
    s = _sol("160-intersection-of-two-linked-lists", "intersection-of-two-linked-lists")
    shared = build_list([8, 4, 5])
    a = build_list([4, 1])
    a.next.next = shared
    b = build_list([5, 6, 1])
    b.next.next.next = shared
    assert s.getIntersectionNode(a, b) is shared
    assert s.getIntersectionNode(b, a) is shared
    # no intersection, equal and unequal lengths
    assert s.getIntersectionNode(build_list([1, 2, 3]), build_list([4, 5, 6])) is None
    assert s.getIntersectionNode(build_list([1]), build_list([2, 3, 4])) is None
    # same list, and intersection at the head of one
    assert s.getIntersectionNode(shared, shared) is shared
    assert s.getIntersectionNode(shared, shared.next) is shared.next
    assert s.getIntersectionNode(None, shared) is None


def test_two_sum_ii():
    s = _sol("167-two-sum-ii-input-array-is-sorted", "two-sum-ii-input-array-is-sorted")
    assert s.twoSum([2, 7, 11, 15], 9) == [1, 2]
    assert s.twoSum([2, 3, 4], 6) == [1, 3]
    assert s.twoSum([-1, 0], -1) == [1, 2]
    assert s.twoSum([5, 5], 10) == [1, 2]
    assert s.twoSum([-3, -1, 0, 4, 9], 8) == [2, 5]
    rng = random.Random(1)
    for _ in range(200):
        n = rng.randint(2, 12)
        nums = sorted(rng.sample(range(-30, 30), n))
        i, j = sorted(rng.sample(range(n), 2))
        target = nums[i] + nums[j]
        a, b = s.twoSum(nums, target)  # several pairs may share a sum, so check validity
        assert 1 <= a < b <= n and nums[a - 1] + nums[b - 1] == target


def test_binary_search_tree_iterator():
    tree = build_tree([7, 3, 15, None, None, 9, 20])
    it = load_solution("173-binary-search-tree-iterator/binary-search-tree-iterator.py", tree,
                       class_name="BSTIterator")
    out = []
    assert it.hasNext() is True
    out.append(it.next())
    out.append(it.next())
    assert it.hasNext() is True
    while it.hasNext():
        out.append(it.next())
    assert out == [3, 7, 9, 15, 20]
    assert it.hasNext() is False

    single = load_solution("173-binary-search-tree-iterator/binary-search-tree-iterator.py", build_tree([1]),
                           class_name="BSTIterator")
    assert single.next() == 1 and single.hasNext() is False

    # skewed trees
    left = load_solution("173-binary-search-tree-iterator/binary-search-tree-iterator.py",
                         build_tree([3, 2, None, 1]), class_name="BSTIterator")
    assert [left.next() for _ in range(3)] == [1, 2, 3]
    right = load_solution("173-binary-search-tree-iterator/binary-search-tree-iterator.py",
                          build_tree([1, None, 2, None, 3]), class_name="BSTIterator")
    assert [right.next() for _ in range(3)] == [1, 2, 3]


def test_first_unique_character():
    s = _sol("387-first-unique-character-in-a-string", "first-unique-character-in-a-string")
    assert s.firstUniqChar("leetcode") == 0
    assert s.firstUniqChar("loveleetcode") == 2
    assert s.firstUniqChar("aabb") == -1
    assert s.firstUniqChar("z") == 0
    assert s.firstUniqChar("aadadaad") == -1
    rng = random.Random(2)
    for _ in range(200):
        w = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 12)))
        c = Counter(w)
        expected = next((i for i, ch in enumerate(w) if c[ch] == 1), -1)
        assert s.firstUniqChar(w) == expected


def _brute_replacement(s, k):
    best = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j + 1]
            if len(sub) - max(Counter(sub).values()) <= k:
                best = max(best, len(sub))
    return best


def test_longest_repeating_character_replacement():
    s = _sol("424-longest-repeating-character-replacement", "longest-repeating-character-replacement")
    assert s.characterReplacement("ABAB", 2) == 4
    assert s.characterReplacement("AABABBA", 1) == 4
    assert s.characterReplacement("A", 0) == 1
    assert s.characterReplacement("ABCD", 0) == 1
    assert s.characterReplacement("ABCD", 4) == 4
    rng = random.Random(3)
    for _ in range(200):
        w = "".join(rng.choice("ABC") for _ in range(rng.randint(1, 12)))
        k = rng.randint(0, len(w))
        assert s.characterReplacement(w, k) == _brute_replacement(w, k)


def _brute_change(amount, coins):
    # count multisets via recursion over coin index
    def go(i, left):
        if left == 0:
            return 1
        if i == len(coins) or left < 0:
            return 0
        return go(i, left - coins[i]) + go(i + 1, left)
    return go(0, amount)


def test_coin_change_ii():
    s = _sol("518-coin-change-ii", "coin-change-ii")
    assert s.change(5, [1, 2, 5]) == 4
    assert s.change(3, [2]) == 0
    assert s.change(10, [10]) == 1
    assert s.change(0, [7]) == 1
    assert s.change(5000, [1]) == 1
    assert s.change(500, [3, 5, 7, 8, 9, 10, 11]) == 35502874
    rng = random.Random(4)
    for _ in range(100):
        coins = rng.sample(range(1, 9), rng.randint(1, 4))
        amount = rng.randint(0, 20)
        assert s.change(amount, coins) == _brute_change(amount, coins)


def _brute_ones(nums, k):
    best = 0
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            if nums[i:j + 1].count(0) <= k:
                best = max(best, j - i + 1)
    return best


def test_max_consecutive_ones_iii():
    s = _sol("1004-max-consecutive-ones-iii", "max-consecutive-ones-iii")
    assert s.longestOnes([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2) == 6
    assert s.longestOnes([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3) == 10
    assert s.longestOnes([0, 0, 0], 0) == 0
    assert s.longestOnes([0, 0, 0], 3) == 3
    assert s.longestOnes([1, 1, 1], 0) == 3
    rng = random.Random(5)
    for _ in range(200):
        nums = [rng.randint(0, 1) for _ in range(rng.randint(1, 14))]
        k = rng.randint(0, len(nums))
        assert s.longestOnes(nums, k) == _brute_ones(nums, k)
