import itertools
import random

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_add_binary():
    s = _sol("67-add-binary", "add-binary")
    assert s.addBinary("11", "1") == "100"
    assert s.addBinary("1010", "1011") == "10101"
    assert s.addBinary("0", "0") == "0"
    assert s.addBinary("1111", "1") == "10000"
    rng = random.Random(1)
    for _ in range(100):
        a, b = rng.randrange(0, 5000), rng.randrange(0, 5000)
        assert s.addBinary(bin(a)[2:], bin(b)[2:]) == bin(a + b)[2:]


def test_sqrtx():
    s = _sol("69-sqrtx", "sqrtx")
    assert [s.mySqrt(x) for x in (0, 1, 2, 3, 4, 8, 9, 15, 16)] == [0, 1, 1, 1, 2, 2, 3, 3, 4]
    assert s.mySqrt(2**31 - 1) == 46340
    for x in range(0, 500):
        r = s.mySqrt(x)
        assert r * r <= x < (r + 1) ** 2


def test_best_time_to_buy_and_sell_stock_ii():
    s = _sol("122-best-time-to-buy-and-sell-stock-ii", "best-time-to-buy-and-sell-stock-ii")
    assert s.maxProfit([7, 1, 5, 3, 6, 4]) == 7
    assert s.maxProfit([1, 2, 3, 4, 5]) == 4
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    assert s.maxProfit([5]) == 0


def test_split_array_largest_sum():
    s = _sol("410-split-array-largest-sum", "split-array-largest-sum")
    assert s.splitArray([7, 2, 5, 10, 8], 2) == 18
    assert s.splitArray([1, 2, 3, 4, 5], 2) == 9
    assert s.splitArray([1, 4, 4], 3) == 4
    assert s.splitArray([5], 1) == 5
    assert s.splitArray([0, 0, 0], 2) == 0
    rng = random.Random(2)
    for _ in range(100):
        n = rng.randint(1, 7)
        nums = [rng.randint(0, 20) for _ in range(n)]
        k = rng.randint(1, n)
        best = min(
            max(sum(nums[a:b]) for a, b in zip((0, *cuts), (*cuts, n)))
            for cuts in itertools.combinations(range(1, n), k - 1)
        )
        assert s.splitArray(nums, k) == best


def test_shortest_unsorted_continuous_subarray():
    s = _sol("581-shortest-unsorted-continuous-subarray", "shortest-unsorted-continuous-subarray")
    assert s.findUnsortedSubarray([2, 6, 4, 8, 10, 9, 15]) == 5
    assert s.findUnsortedSubarray([1, 2, 3, 4]) == 0
    assert s.findUnsortedSubarray([1]) == 0
    assert s.findUnsortedSubarray([2, 1]) == 2
    assert s.findUnsortedSubarray([1, 3, 2, 2, 2]) == 4
    rng = random.Random(3)
    for _ in range(200):
        nums = [rng.randint(0, 6) for _ in range(rng.randint(1, 9))]
        srt = sorted(nums)
        diff = [i for i in range(len(nums)) if nums[i] != srt[i]]
        assert s.findUnsortedSubarray(nums) == (diff[-1] - diff[0] + 1 if diff else 0)


def test_valid_palindrome_ii():
    s = _sol("680-valid-palindrome-ii", "valid-palindrome-ii")
    assert s.validPalindrome("aba") is True
    assert s.validPalindrome("abca") is True
    assert s.validPalindrome("abc") is False
    assert s.validPalindrome("a") is True
    assert s.validPalindrome("deeee") is True
    assert s.validPalindrome("abcdeba") is False
    rng = random.Random(4)
    for _ in range(200):
        t = "".join(rng.choice("ab") for _ in range(rng.randint(1, 8)))
        expected = t == t[::-1] or any(
            (u := t[:i] + t[i + 1:]) == u[::-1] for i in range(len(t))
        )
        assert s.validPalindrome(t) is expected


def test_partition_labels():
    s = _sol("763-partition-labels", "partition-labels")
    assert s.partitionLabels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert s.partitionLabels("eccbbbbdec") == [10]
    assert s.partitionLabels("a") == [1]
    assert s.partitionLabels("abc") == [1, 1, 1]
