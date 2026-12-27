"""Tests for batch r85: 964, 972, 974, 975, 976, 977, 978, 979."""
import random
from itertools import combinations

from helpers import build_tree, load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_964_least_operators_to_express_number():
    s = sol("964-least-operators-to-express-number", "least-operators-to-express-number")
    assert s.leastOpsExpressTarget(3, 19) == 5
    assert s.leastOpsExpressTarget(5, 501) == 8
    assert s.leastOpsExpressTarget(100, 100000000) == 3
    assert s.leastOpsExpressTarget(2, 1) == 1
    assert s.leastOpsExpressTarget(2, 2) == 0


def test_964_matches_dp_bruteforce():
    s = sol("964-least-operators-to-express-number", "least-operators-to-express-number")

    def brute(x, target):
        # cost of +/- x^k as a term including its leading operator
        cost = lambda k: 2 if k == 0 else k
        limit = target * x + 1
        import heapq
        pq = [(0, 0)]
        dist = {0: 0}
        while pq:
            d, v = heapq.heappop(pq)
            if dist.get(v, 1 << 60) < d:
                continue
            if v == target:
                return d - 1  # the first term has no leading operator
            k = 0
            while x ** k <= limit:
                for nv in (v + x ** k, v - x ** k):
                    if 0 <= nv <= limit and d + cost(k) < dist.get(nv, 1 << 60):
                        dist[nv] = d + cost(k)
                        heapq.heappush(pq, (d + cost(k), nv))
                k += 1
        return None

    for x in (2, 3, 4, 5):
        for target in range(1, 60):
            assert s.leastOpsExpressTarget(x, target) == brute(x, target), (x, target)


def test_972_equal_rational_numbers():
    s = sol("972-equal-rational-numbers", "equal-rational-numbers")
    assert s.isRationalEqual("0.(52)", "0.5(25)") is True
    assert s.isRationalEqual("0.1666(6)", "0.166(66)") is True
    assert s.isRationalEqual("0.9(9)", "1.") is True
    assert s.isRationalEqual("0.(9)", "1") is True
    assert s.isRationalEqual("123", "123.0") is True
    assert s.isRationalEqual("0.(1)", "0.(11)") is True
    assert s.isRationalEqual("0.1", "0.(1)") is False
    assert s.isRationalEqual("1", "2") is False
    assert s.isRationalEqual("0.(3)", "0.3") is False


def test_974_subarray_sums_divisible_by_k():
    s = sol("974-subarray-sums-divisible-by-k", "subarray-sums-divisible-by-k")
    assert s.subarraysDivByK([4, 5, 0, -2, -3, 1], 5) == 7
    assert s.subarraysDivByK([5], 9) == 0
    assert s.subarraysDivByK([0, 0, 0], 2) == 6
    rng = random.Random(974)
    for _ in range(200):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(1, 12))]
        k = rng.randint(2, 9)
        expected = sum(sum(nums[i:j]) % k == 0
                       for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))
        assert s.subarraysDivByK(nums, k) == expected


def test_975_odd_even_jump():
    s = sol("975-odd-even-jump", "odd-even-jump")
    assert s.oddEvenJumps([10, 13, 12, 14, 15]) == 2
    assert s.oddEvenJumps([2, 3, 1, 1, 4]) == 3
    assert s.oddEvenJumps([5, 1, 3, 4, 2]) == 3
    assert s.oddEvenJumps([7]) == 1
    rng = random.Random(975)
    for _ in range(300):
        arr = [rng.randint(0, 8) for _ in range(rng.randint(1, 10))]
        n = len(arr)

        def good(i):
            odd = True
            while i != n - 1:
                cands = [j for j in range(i + 1, n)
                         if (arr[j] >= arr[i] if odd else arr[j] <= arr[i])]
                if not cands:
                    return False
                if odd:
                    m = min(arr[j] for j in cands)
                else:
                    m = max(arr[j] for j in cands)
                i = min(j for j in cands if arr[j] == m)
                odd = not odd
            return True

        assert s.oddEvenJumps(arr) == sum(good(i) for i in range(n)), arr


def test_976_largest_perimeter_triangle():
    s = sol("976-largest-perimeter-triangle", "largest-perimeter-triangle")
    assert s.largestPerimeter([2, 1, 2]) == 5
    assert s.largestPerimeter([1, 2, 1, 10]) == 0
    assert s.largestPerimeter([1, 1, 2]) == 0
    rng = random.Random(976)
    for _ in range(200):
        nums = [rng.randint(1, 15) for _ in range(rng.randint(3, 8))]
        expected = max([a + b + c for a, b, c in combinations(nums, 3)
                        if a + b > c and a + c > b and b + c > a], default=0)
        assert s.largestPerimeter(nums) == expected


def test_977_squares_of_a_sorted_array():
    s = sol("977-squares-of-a-sorted-array", "squares-of-a-sorted-array")
    assert s.sortedSquares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert s.sortedSquares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    assert s.sortedSquares([-5]) == [25]
    assert s.sortedSquares([1, 2, 3]) == [1, 4, 9]
    rng = random.Random(977)
    for _ in range(100):
        nums = sorted(rng.randint(-30, 30) for _ in range(rng.randint(1, 15)))
        assert s.sortedSquares(nums) == sorted(n * n for n in nums)


def test_978_longest_turbulent_subarray():
    s = sol("978-longest-turbulent-subarray", "longest-turbulent-subarray")
    assert s.maxTurbulenceSize([9, 4, 2, 10, 7, 8, 8, 1, 9]) == 5
    assert s.maxTurbulenceSize([4, 8, 12, 16]) == 2
    assert s.maxTurbulenceSize([100]) == 1
    assert s.maxTurbulenceSize([9, 9]) == 1
    rng = random.Random(978)
    for _ in range(200):
        arr = [rng.randint(0, 5) for _ in range(rng.randint(1, 10))]
        n = len(arr)

        def turbulent(a, b):
            seg = arr[a:b + 1]
            if len(seg) == 1:
                return True
            signs = [(seg[i] > seg[i + 1]) - (seg[i] < seg[i + 1]) for i in range(len(seg) - 1)]
            return all(sg != 0 for sg in signs) and all(
                signs[i] != signs[i + 1] for i in range(len(signs) - 1))

        expected = max(b - a + 1 for a in range(n) for b in range(a, n) if turbulent(a, b))
        assert s.maxTurbulenceSize(arr) == expected, arr


def test_979_distribute_coins_in_binary_tree():
    s = sol("979-distribute-coins-in-binary-tree", "distribute-coins-in-binary-tree")
    assert s.distributeCoins(build_tree([3, 0, 0])) == 2
    assert s.distributeCoins(build_tree([0, 3, 0])) == 3
    assert s.distributeCoins(build_tree([1, 0, 2])) == 2
    assert s.distributeCoins(build_tree([1, 0, 0, None, 3])) == 4
    assert s.distributeCoins(build_tree([1])) == 0
    # right-skewed chain, all coins at the bottom: edges carry 3, 2, 1
    root = build_tree([0, None, 0, None, 0, None, 4])
    assert s.distributeCoins(root) == 3 + 2 + 1
