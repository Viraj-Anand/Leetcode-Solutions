"""Tests for batch r61: 756, 757, 761, 762, 764, 765, 766, 767."""
import random
from collections import Counter
from itertools import product

from helpers import load_solution


def sol(folder, slug, *args, cls="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=cls)


def test_pyramid_transition_matrix():
    s = sol("756-pyramid-transition-matrix", "pyramid-transition-matrix")
    assert s.pyramidTransition("BCD", ["BCC", "CDE", "CEA", "FFF"]) is True
    assert s.pyramidTransition("AAAA", ["AAB", "AAC", "BCD", "BBE", "DEF"]) is False
    assert s.pyramidTransition("AB", []) is False

    def brute(row, allowed):
        if len(row) == 1:
            return True
        opts = [[t[2] for t in allowed if t[:2] == row[i:i + 2]] for i in range(len(row) - 1)]
        return any(brute("".join(n), allowed) for n in product(*opts))

    rnd = random.Random(1)
    triples = [a + b + c for a in "ABC" for b in "ABC" for c in "ABC"]
    for _ in range(100):
        allowed = rnd.sample(triples, rnd.randint(0, 20))
        bottom = "".join(rnd.choice("ABC") for _ in range(rnd.randint(2, 5)))
        assert s.pyramidTransition(bottom, allowed) == brute(bottom, allowed)


def test_set_intersection_size_at_least_two():
    s = sol("757-set-intersection-size-at-least-two", "set-intersection-size-at-least-two")
    assert s.intersectionSizeTwo([[1, 3], [3, 7], [8, 9]]) == 5
    assert s.intersectionSizeTwo([[1, 3], [1, 4], [2, 5], [3, 5]]) == 3
    assert s.intersectionSizeTwo([[1, 2], [2, 3], [2, 4], [4, 5]]) == 5

    def brute(iv):
        hi = max(e for _, e in iv)
        pts = range(hi + 1)
        for k in range(2, hi + 2):
            from itertools import combinations
            for c in combinations(pts, k):
                cs = set(c)
                if all(sum(1 for p in range(a, b + 1) if p in cs) >= 2 for a, b in iv):
                    return k

    rnd = random.Random(2)
    for _ in range(60):
        iv = []
        for _ in range(rnd.randint(1, 4)):
            a = rnd.randint(0, 6)
            iv.append([a, rnd.randint(a + 1, 7)])
        assert s.intersectionSizeTwo([list(x) for x in iv]) == brute(iv)


def test_special_binary_string():
    s = sol("761-special-binary-string", "special-binary-string")
    assert s.makeLargestSpecial("11011000") == "11100100"
    assert s.makeLargestSpecial("10") == "10"
    assert s.makeLargestSpecial("1010") == "1010"
    assert s.makeLargestSpecial("101100") == "110010"


def test_prime_number_of_set_bits():
    s = sol("762-prime-number-of-set-bits-in-binary-representation",
            "prime-number-of-set-bits-in-binary-representation")
    assert s.countPrimeSetBits(6, 10) == 4
    assert s.countPrimeSetBits(10, 15) == 5
    assert s.countPrimeSetBits(1, 1) == 0
    isp = lambda n: n > 1 and all(n % d for d in range(2, n))
    assert s.countPrimeSetBits(1, 1000) == sum(isp(bin(x).count("1")) for x in range(1, 1001))


def test_largest_plus_sign():
    s = sol("764-largest-plus-sign", "largest-plus-sign")
    assert s.orderOfLargestPlusSign(5, [[4, 2]]) == 2
    assert s.orderOfLargestPlusSign(1, [[0, 0]]) == 0

    def brute(n, mines):
        m = {tuple(x) for x in mines}
        best = 0
        for r in range(n):
            for c in range(n):
                k = 0
                while all(0 <= r + dr * k < n and 0 <= c + dc * k < n and (r + dr * k, c + dc * k) not in m
                          for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    k += 1
                best = max(best, k)
        return best

    rnd = random.Random(3)
    for _ in range(100):
        n = rnd.randint(1, 7)
        cells = [[r, c] for r in range(n) for c in range(n)]
        mines = rnd.sample(cells, rnd.randint(1, len(cells)))
        assert s.orderOfLargestPlusSign(n, [list(x) for x in mines]) == brute(n, mines)


def test_couples_holding_hands():
    s = sol("765-couples-holding-hands", "couples-holding-hands")
    assert s.minSwapsCouples([0, 2, 1, 3]) == 1
    assert s.minSwapsCouples([3, 2, 0, 1]) == 0
    assert s.minSwapsCouples([5, 4, 2, 6, 3, 1, 0, 7]) == 2

    def brute(row):
        row = list(row)
        n = len(row) // 2
        ans = 0
        for i in range(0, 2 * n, 2):
            want = row[i] ^ 1
            if row[i + 1] != want:
                j = row.index(want)
                row[i + 1], row[j] = row[j], row[i + 1]
                ans += 1
        return ans

    rnd = random.Random(4)
    for _ in range(100):
        row = list(range(2 * rnd.randint(2, 10)))
        rnd.shuffle(row)
        assert s.minSwapsCouples(row[:]) == brute(row)


def test_toeplitz_matrix():
    s = sol("766-toeplitz-matrix", "toeplitz-matrix")
    assert s.isToeplitzMatrix([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]) is True
    assert s.isToeplitzMatrix([[1, 2], [2, 2]]) is False
    assert s.isToeplitzMatrix([[7]]) is True
    assert s.isToeplitzMatrix([[1, 2, 3]]) is True


def test_reorganize_string():
    s = sol("767-reorganize-string", "reorganize-string")
    assert s.reorganizeString("aaab") == ""
    out = s.reorganizeString("aab")
    assert sorted(out) == sorted("aab") and all(a != b for a, b in zip(out, out[1:]))
    assert s.reorganizeString("a") == "a"
    rnd = random.Random(5)
    for _ in range(200):
        t = "".join(rnd.choice("abcd") for _ in range(rnd.randint(1, 12)))
        out = s.reorganizeString(t)
        possible = max(Counter(t).values()) <= (len(t) + 1) // 2
        if possible:
            assert Counter(out) == Counter(t) and all(a != b for a, b in zip(out, out[1:]))
        else:
            assert out == ""
