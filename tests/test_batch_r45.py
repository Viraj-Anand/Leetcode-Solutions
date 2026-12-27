import random

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_number_complement():
    s = _sol("476-number-complement", "number-complement")
    assert s.findComplement(5) == 2
    assert s.findComplement(1) == 0
    assert s.findComplement(2 ** 31 - 1) == 0
    assert s.findComplement(10) == 5


def test_total_hamming_distance():
    s = _sol("477-total-hamming-distance", "total-hamming-distance")
    assert s.totalHammingDistance([4, 14, 2]) == 6
    assert s.totalHammingDistance([4, 14, 4]) == 4
    assert s.totalHammingDistance([7]) == 0
    rng = random.Random(3)
    for _ in range(30):
        a = [rng.randint(0, 10 ** 9) for _ in range(rng.randint(1, 12))]
        brute = sum(bin(a[i] ^ a[j]).count("1") for i in range(len(a)) for j in range(i))
        assert s.totalHammingDistance(a) == brute


def test_sliding_window_median():
    s = _sol("480-sliding-window-median", "sliding-window-median")
    assert s.medianSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [1, -1, -1, 3, 5, 6]
    assert s.medianSlidingWindow([1, 2, 3, 4, 2, 3, 1, 4, 2], 3) == [2, 3, 3, 3, 2, 3, 2]
    assert s.medianSlidingWindow([2147483647, 2147483647], 2) == [2147483647.0]
    assert s.medianSlidingWindow([5], 1) == [5.0]
    rng = random.Random(4)
    for _ in range(100):
        a = [rng.randint(-5, 5) for _ in range(rng.randint(1, 25))]
        k = rng.randint(1, len(a))
        exp = []
        for i in range(len(a) - k + 1):
            w = sorted(a[i:i + k])
            exp.append(float(w[k // 2]) if k % 2 else (w[k // 2 - 1] + w[k // 2]) / 2)
        assert s.medianSlidingWindow(a, k) == exp


def test_magical_string():
    s = _sol("481-magical-string", "magical-string")
    assert s.magicalString(6) == 3
    assert s.magicalString(1) == 1
    assert s.magicalString(3) == 1
    assert s.magicalString(20) == 10
    assert s.magicalString(100000) == 49972


def test_license_key_formatting():
    s = _sol("482-license-key-formatting", "license-key-formatting")
    assert s.licenseKeyFormatting("5F3Z-2e-9-w", 4) == "5F3Z-2E9W"
    assert s.licenseKeyFormatting("2-5g-3-J", 2) == "2-5G-3J"
    assert s.licenseKeyFormatting("---", 3) == ""
    assert s.licenseKeyFormatting("a", 1) == "A"
    assert s.licenseKeyFormatting("abcd", 2) == "AB-CD"


def test_predict_the_winner():
    s = _sol("486-predict-the-winner", "predict-the-winner")
    assert s.predictTheWinner([1, 5, 2]) is False
    assert s.predictTheWinner([1, 5, 233, 7]) is True
    assert s.predictTheWinner([3]) is True
    assert s.predictTheWinner([2, 2]) is True
    from functools import lru_cache
    rng = random.Random(5)
    for _ in range(60):
        a = tuple(rng.randint(0, 10) for _ in range(rng.randint(1, 9)))

        @lru_cache(None)
        def best(i, j):
            if i > j:
                return 0
            return max(a[i] + sum(a[i + 1:j + 1]) - best(i + 1, j),
                       a[j] + sum(a[i:j]) - best(i, j - 1))
        assert s.predictTheWinner(list(a)) == (2 * best(0, len(a) - 1) >= sum(a))


def test_non_decreasing_subsequences():
    s = _sol("491-non-decreasing-subsequences", "non-decreasing-subsequences")
    norm = lambda r: sorted(map(tuple, r))
    assert norm(s.findSubsequences([4, 6, 7, 7])) == norm(
        [[4, 6], [4, 6, 7], [4, 6, 7, 7], [4, 7], [4, 7, 7], [6, 7], [6, 7, 7], [7, 7]])
    assert norm(s.findSubsequences([4, 4, 3, 2, 1])) == [(4, 4)]
    assert s.findSubsequences([1]) == []
    rng = random.Random(6)
    for _ in range(40):
        a = [rng.randint(-3, 3) for _ in range(rng.randint(1, 10))]
        exp = set()
        for m in range(1, 1 << len(a)):
            sub = tuple(a[i] for i in range(len(a)) if m >> i & 1)
            if len(sub) >= 2 and all(sub[i] <= sub[i + 1] for i in range(len(sub) - 1)):
                exp.add(sub)
        got = s.findSubsequences(a)
        assert len(got) == len(set(map(tuple, got)))
        assert set(map(tuple, got)) == exp


def test_reverse_pairs():
    s = _sol("493-reverse-pairs", "reverse-pairs")
    assert s.reversePairs([1, 3, 2, 3, 1]) == 2
    assert s.reversePairs([2, 4, 3, 5, 1]) == 3
    assert s.reversePairs([]) == 0
    assert s.reversePairs([2147483647, 2147483647, -2147483647, -2147483647]) == 5
    rng = random.Random(7)
    for _ in range(50):
        a = [rng.randint(-10, 10) for _ in range(rng.randint(0, 30))]
        assert s.reversePairs(a) == sum(a[i] > 2 * a[j] for i in range(len(a)) for j in range(i + 1, len(a)))
