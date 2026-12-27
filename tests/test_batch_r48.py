import random
from collections import Counter
from itertools import combinations, permutations

from helpers import build_tree, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_detect_capital():
    s = _sol("520-detect-capital", "detect-capital")
    for w, exp in [("USA", True), ("leetcode", True), ("Google", True), ("FlaG", False),
                   ("g", True), ("G", True), ("gOOGLE", False), ("GoOgle", False)]:
        assert s.detectCapitalUse(w) is exp


def test_longest_uncommon_subsequence_i():
    s = _sol("521-longest-uncommon-subsequence-i", "longest-uncommon-subsequence-i")
    assert s.findLUSlength("aba", "cdc") == 3
    assert s.findLUSlength("aaa", "bbb") == 3
    assert s.findLUSlength("aaa", "aaa") == -1
    assert s.findLUSlength("abc", "ab") == 3
    assert s.findLUSlength("a", "b") == 1


def test_continuous_subarray_sum():
    s = _sol("523-continuous-subarray-sum", "continuous-subarray-sum")
    assert s.checkSubarraySum([23, 2, 4, 6, 7], 6) is True
    assert s.checkSubarraySum([23, 2, 6, 4, 7], 6) is True
    assert s.checkSubarraySum([23, 2, 6, 4, 7], 13) is False
    assert s.checkSubarraySum([5], 5) is False
    assert s.checkSubarraySum([0, 0], 1) is True
    assert s.checkSubarraySum([0], 1) is False
    rng = random.Random(523)
    for _ in range(300):
        nums = [rng.randint(0, 10) for _ in range(rng.randint(1, 8))]
        k = rng.randint(1, 9)
        exp = any(sum(nums[i:j]) % k == 0 for i in range(len(nums)) for j in range(i + 2, len(nums) + 1))
        assert s.checkSubarraySum(nums, k) is exp, (nums, k)


def _is_subseq(w, t):
    it = iter(t)
    return all(c in it for c in w)


def test_longest_word_in_dictionary_through_deleting():
    s = _sol("524-longest-word-in-dictionary-through-deleting", "longest-word-in-dictionary-through-deleting")
    assert s.findLongestWord("abpcplea", ["ale", "apple", "monkey", "plea"]) == "apple"
    assert s.findLongestWord("abpcplea", ["a", "b", "c"]) == "a"
    assert s.findLongestWord("abc", ["xyz"]) == ""
    rng = random.Random(524)
    for _ in range(300):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(1, 8)))
        d = ["".join(rng.choice("abc") for _ in range(rng.randint(1, 5))) for _ in range(rng.randint(1, 6))]
        ok = [w for w in d if _is_subseq(w, t)]
        exp = min(ok, key=lambda w: (-len(w), w)) if ok else ""
        assert s.findLongestWord(t, d) == exp, (t, d)


def test_contiguous_array():
    s = _sol("525-contiguous-array", "contiguous-array")
    assert s.findMaxLength([0, 1]) == 2
    assert s.findMaxLength([0, 1, 0]) == 2
    assert s.findMaxLength([0]) == 0
    assert s.findMaxLength([1, 1, 1]) == 0
    rng = random.Random(525)
    for _ in range(300):
        nums = [rng.randint(0, 1) for _ in range(rng.randint(1, 12))]
        exp = max((j - i for i in range(len(nums)) for j in range(i + 1, len(nums) + 1)
                   if 2 * sum(nums[i:j]) == j - i), default=0)
        assert s.findMaxLength(nums) == exp, nums


def test_beautiful_arrangement():
    s = _sol("526-beautiful-arrangement", "beautiful-arrangement")
    known = {1: 1, 2: 2, 3: 3, 4: 8, 5: 10, 6: 36, 7: 41, 8: 132, 15: 24679}
    for n, v in known.items():
        assert s.countArrangement(n) == v
    for n in range(1, 8):
        brute = sum(all(p % (i + 1) == 0 or (i + 1) % p == 0 for i, p in enumerate(perm))
                    for perm in permutations(range(1, n + 1)))
        assert s.countArrangement(n) == brute


def test_minimum_absolute_difference_in_bst():
    s = _sol("530-minimum-absolute-difference-in-bst", "minimum-absolute-difference-in-bst")
    assert s.getMinimumDifference(build_tree([4, 2, 6, 1, 3])) == 1
    assert s.getMinimumDifference(build_tree([1, 0, 48, None, None, 12, 49])) == 1
    assert s.getMinimumDifference(build_tree([5, 3])) == 2
    assert s.getMinimumDifference(build_tree([236, 104, 701, None, 227, None, 911])) == 9


def test_k_diff_pairs_in_an_array():
    s = _sol("532-k-diff-pairs-in-an-array", "k-diff-pairs-in-an-array")
    assert s.findPairs([3, 1, 4, 1, 5], 2) == 2
    assert s.findPairs([1, 2, 3, 4, 5], 1) == 4
    assert s.findPairs([1, 3, 1, 5, 4], 0) == 1
    assert s.findPairs([1], 0) == 0
    rng = random.Random(532)
    for _ in range(300):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 10))]
        k = rng.randint(0, 6)
        exp = len({tuple(sorted((nums[i], nums[j]))) for i, j in combinations(range(len(nums)), 2)
                   if abs(nums[i] - nums[j]) == k})
        assert s.findPairs(nums, k) == exp, (nums, k)
