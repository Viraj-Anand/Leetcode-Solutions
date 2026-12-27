"""Tests for 352, 355, 357, 368, 372, 373, 376, 382."""
import heapq
import itertools
import random
from collections import Counter

from helpers import build_list, load_solution


def test_summary_ranges():
    s = load_solution("352-data-stream-as-disjoint-intervals/data-stream-as-disjoint-intervals.py",
                      class_name="SummaryRanges")
    assert s.getIntervals() == []
    for v, exp in [(1, [[1, 1]]), (3, [[1, 1], [3, 3]]), (7, [[1, 1], [3, 3], [7, 7]]),
                   (2, [[1, 3], [7, 7]]), (6, [[1, 3], [6, 7]]), (2, [[1, 3], [6, 7]])]:
        s.addNum(v)
        assert s.getIntervals() == exp
    rng = random.Random(352)
    for _ in range(100):
        s = load_solution("352-data-stream-as-disjoint-intervals/data-stream-as-disjoint-intervals.py",
                          class_name="SummaryRanges")
        seen = set()
        for _ in range(25):
            v = rng.randint(0, 20)
            seen.add(v)
            s.addNum(v)
            exp = []
            for x in sorted(seen):
                if exp and exp[-1][1] == x - 1:
                    exp[-1][1] = x
                else:
                    exp.append([x, x])
            assert s.getIntervals() == exp


def test_design_twitter():
    t = load_solution("355-design-twitter/design-twitter.py", class_name="Twitter")
    t.postTweet(1, 5)
    assert t.getNewsFeed(1) == [5]
    t.follow(1, 2)
    t.postTweet(2, 6)
    assert t.getNewsFeed(1) == [6, 5]
    t.unfollow(1, 2)
    assert t.getNewsFeed(1) == [5]
    assert t.getNewsFeed(9) == []
    t.unfollow(3, 4)  # unfollowing a non-followee is a no-op
    t.follow(1, 1)    # following yourself must not duplicate tweets
    assert t.getNewsFeed(1) == [5]
    for i in range(20):
        t.postTweet(1, 100 + i)
    assert t.getNewsFeed(1) == list(range(119, 109, -1))


def test_count_numbers_with_unique_digits():
    s = load_solution("357-count-numbers-with-unique-digits/count-numbers-with-unique-digits.py")
    assert [s.countNumbersWithUniqueDigits(n) for n in range(4)] == [1, 10, 91, 739]
    for n in range(0, 5):
        assert s.countNumbersWithUniqueDigits(n) == sum(len(set(str(x))) == len(str(x)) for x in range(10 ** n))
    assert s.countNumbersWithUniqueDigits(8) == 2345851


def test_largest_divisible_subset():
    s = load_solution("368-largest-divisible-subset/largest-divisible-subset.py")
    assert len(s.largestDivisibleSubset([1, 2, 3])) == 2
    assert s.largestDivisibleSubset([1, 2, 4, 8]) == [1, 2, 4, 8]
    assert s.largestDivisibleSubset([5]) == [5]
    assert s.largestDivisibleSubset([]) == []
    rng = random.Random(368)
    for _ in range(200):
        nums = rng.sample(range(1, 40), rng.randint(1, 8))
        out = s.largestDivisibleSubset(nums)
        assert set(out) <= set(nums)
        assert all(a % b == 0 or b % a == 0 for a, b in itertools.combinations(out, 2))
        best = max(k for k in range(1, len(nums) + 1) for c in itertools.combinations(nums, k)
                   if all(a % b == 0 or b % a == 0 for a, b in itertools.combinations(c, 2)))
        assert len(out) == best


def test_super_pow():
    s = load_solution("372-super-pow/super-pow.py")
    assert s.superPow(2, [3]) == 8
    assert s.superPow(2, [1, 0]) == 1024
    assert s.superPow(1, [4, 3, 3, 8, 5, 2]) == 1
    assert s.superPow(2147483647, [2, 0, 0]) == 1198
    assert s.superPow(1337, [5]) == 0
    rng = random.Random(372)
    for _ in range(200):
        a = rng.randint(1, 10 ** 9)
        b = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(rng.randint(0, 6))]
        assert s.superPow(a, b) == pow(a, int("".join(map(str, b))), 1337)


def test_k_smallest_pairs():
    s = load_solution("373-find-k-pairs-with-smallest-sums/find-k-pairs-with-smallest-sums.py")
    assert s.kSmallestPairs([1, 7, 11], [2, 4, 6], 3) == [[1, 2], [1, 4], [1, 6]]
    assert s.kSmallestPairs([1, 1, 2], [1, 2, 3], 2) == [[1, 1], [1, 1]]
    assert s.kSmallestPairs([1, 2], [3], 3) == [[1, 3], [2, 3]]
    assert s.kSmallestPairs([], [1], 2) == []
    rng = random.Random(373)
    for _ in range(200):
        a = sorted(rng.randint(0, 10) for _ in range(rng.randint(1, 6)))
        b = sorted(rng.randint(0, 10) for _ in range(rng.randint(1, 6)))
        k = rng.randint(1, 40)
        out = s.kSmallestPairs(a, b, k)
        allp = sorted(a_ + b_ for a_ in a for b_ in b)[:k]
        assert [x + y for x, y in out] == allp
        assert not (Counter(map(tuple, out)) - Counter((x, y) for x in a for y in b))


def test_wiggle_max_length():
    s = load_solution("376-wiggle-subsequence/wiggle-subsequence.py")
    assert s.wiggleMaxLength([1, 7, 4, 9, 2, 5]) == 6
    assert s.wiggleMaxLength([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]) == 7
    assert s.wiggleMaxLength([1, 2, 3, 4, 5, 6, 7, 8, 9]) == 2
    assert s.wiggleMaxLength([3]) == 1
    assert s.wiggleMaxLength([4, 4, 4]) == 1
    assert s.wiggleMaxLength([]) == 0

    def brute(nums):
        best = 0
        for mask in range(1, 1 << len(nums)):
            sub = [x for i, x in enumerate(nums) if mask >> i & 1]
            d = [b - a for a, b in zip(sub, sub[1:])]
            if all(x != 0 for x in d) and all(x * y < 0 for x, y in zip(d, d[1:])):
                best = max(best, len(sub))
        return best
    rng = random.Random(376)
    for _ in range(150):
        nums = [rng.randint(0, 5) for _ in range(rng.randint(1, 9))]
        assert s.wiggleMaxLength(nums) == brute(nums)


def test_linked_list_random_node():
    vals = [1, 2, 3, 4]
    s = load_solution("382-linked-list-random-node/linked-list-random-node.py", build_list(vals))
    assert load_solution("382-linked-list-random-node/linked-list-random-node.py",
                         build_list([7])).getRandom() == 7
    random.seed(382)
    counts = Counter(s.getRandom() for _ in range(8000))
    assert set(counts) == set(vals)
    assert all(1700 < c < 2300 for c in counts.values())  # ~2000 each
