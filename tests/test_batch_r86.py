"""Tests for batch r86: 980, 982, 983, 984, 985, 986 (as 1028), 987, 988."""
import random
from itertools import product

from helpers import build_tree, load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


# ---- 980 ----
def test_980_unique_paths_iii():
    s = sol("980-unique-paths-iii", "unique-paths-iii")
    assert s.uniquePathsIII([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]) == 2
    assert s.uniquePathsIII([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]) == 4
    assert s.uniquePathsIII([[0, 1], [2, 0]]) == 0
    assert s.uniquePathsIII([[1, 2]]) == 1


# ---- 982 ----
def test_982_triples_with_bitwise_and_equal_to_zero():
    s = sol("982-triples-with-bitwise-and-equal-to-zero", "triples-with-bitwise-and-equal-to-zero")
    assert s.countTriplets([2, 1, 3]) == 12
    assert s.countTriplets([0, 0, 0]) == 27
    assert s.countTriplets([1]) == 0
    assert s.countTriplets([0]) == 1


def test_982_matches_bruteforce():
    s = sol("982-triples-with-bitwise-and-equal-to-zero", "triples-with-bitwise-and-equal-to-zero")
    rng = random.Random(982)
    for _ in range(30):
        nums = [rng.randrange(16) for _ in range(rng.randint(1, 8))]
        expected = sum(1 for a, b, c in product(nums, repeat=3) if a & b & c == 0)
        assert s.countTriplets(nums) == expected


# ---- 983 ----
def test_983_minimum_cost_for_tickets():
    s = sol("983-minimum-cost-for-tickets", "minimum-cost-for-tickets")
    assert s.mincostTickets([1, 4, 6, 7, 8, 20], [2, 7, 15]) == 11
    assert s.mincostTickets([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31], [2, 7, 15]) == 17
    assert s.mincostTickets([1], [2, 7, 15]) == 2


def test_983_matches_bruteforce():
    s = sol("983-minimum-cost-for-tickets", "minimum-cost-for-tickets")
    rng = random.Random(983)
    for _ in range(40):
        days = sorted(rng.sample(range(1, 61), rng.randint(1, 15)))
        costs = sorted(rng.randint(1, 20) for _ in range(3))
        from functools import lru_cache

        @lru_cache(None)
        def f(i):
            if i == len(days):
                return 0
            best = float("inf")
            for c, d in zip(costs, (1, 7, 30)):
                j = i
                while j < len(days) and days[j] < days[i] + d:
                    j += 1
                best = min(best, c + f(j))
            return best

        assert s.mincostTickets(days, costs) == f(0)


# ---- 984 ----
def test_984_string_without_aaa_or_bbb():
    s = sol("984-string-without-aaa-or-bbb", "string-without-aaa-or-bbb")
    for a in range(0, 8):
        for b in range(0, 8):
            if max(a, b) > 2 * min(a, b) + 2:
                continue  # no valid answer exists
            r = s.strWithout3a3b(a, b)
            assert r.count("a") == a and r.count("b") == b
            assert "aaa" not in r and "bbb" not in r


# ---- 985 ----
def test_985_sum_of_even_numbers_after_queries():
    s = sol("985-sum-of-even-numbers-after-queries", "sum-of-even-numbers-after-queries")
    assert s.sumEvenAfterQueries([1, 2, 3, 4], [[1, 0], [-3, 1], [-4, 0], [2, 3]]) == [8, 6, 2, 4]
    assert s.sumEvenAfterQueries([1], [[4, 0]]) == [0]


def test_985_matches_bruteforce():
    s = sol("985-sum-of-even-numbers-after-queries", "sum-of-even-numbers-after-queries")
    rng = random.Random(985)
    for _ in range(30):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 8))]
        queries = [[rng.randint(-10, 10), rng.randrange(len(nums))] for _ in range(10)]
        ref, expected = list(nums), []
        for v, i in queries:
            ref[i] += v
            expected.append(sum(x for x in ref if x % 2 == 0))
        assert s.sumEvenAfterQueries(list(nums), queries) == expected


# ---- 986 (stored as 1028-interval-list-intersections) ----
def test_986_interval_list_intersections_existing_folder():
    s = sol("1028-interval-list-intersections", "interval-list-intersections")
    assert s.intervalIntersection(
        [[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]
    ) == [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]
    assert s.intervalIntersection([[1, 3], [5, 9]], []) == []


# ---- 987 ----
def test_987_vertical_order_traversal():
    s = sol("987-vertical-order-traversal-of-a-binary-tree", "vertical-order-traversal-of-a-binary-tree")
    assert s.verticalTraversal(build_tree([3, 9, 20, None, None, 15, 7])) == [[9], [3, 15], [20], [7]]
    assert s.verticalTraversal(build_tree([1, 2, 3, 4, 5, 6, 7])) == [[4], [2], [1, 5, 6], [3], [7]]
    assert s.verticalTraversal(build_tree([1, 2, 3, 4, 6, 5, 7])) == [[4], [2], [1, 5, 6], [3], [7]]
    assert s.verticalTraversal(build_tree([1])) == [[1]]


# ---- 988 ----
def test_988_smallest_string_from_leaf():
    s = sol("988-smallest-string-starting-from-leaf", "smallest-string-starting-from-leaf")
    assert s.smallestFromLeaf(build_tree([0, 1, 2, 3, 4, 3, 4])) == "dba"
    assert s.smallestFromLeaf(build_tree([25, 1, 3, 1, 3, 0, 2])) == "adz"
    assert s.smallestFromLeaf(build_tree([2, 2, 1, None, 1, 0, None, 0])) == "abc"
    assert s.smallestFromLeaf(build_tree([0])) == "a"
