"""Tests for batch r58: 705, 706, 709, 712, 714, 718, 720, 721."""
import random
from functools import lru_cache

from helpers import load_solution


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


# ---------- 705 design-hashset ----------
def _hashset():
    return _sol("705-design-hashset", "design-hashset", class_name="MyHashSet")


def test_hashset_basic():
    s = _hashset()
    s.add(1)
    s.add(2)
    assert s.contains(1) is True
    assert s.contains(3) is False
    s.add(2)
    assert s.contains(2) is True
    s.remove(2)
    assert s.contains(2) is False
    s.remove(99)  # absent: no-op


def test_hashset_collisions_and_random():
    s = _hashset()
    ref = set()
    rng = random.Random(705)
    for _ in range(3000):
        k = rng.choice([0, 1009, 2018, 10**6, rng.randint(0, 10**6)])
        op = rng.choice("acr")
        if op == "a":
            s.add(k)
            ref.add(k)
        elif op == "r":
            s.remove(k)
            ref.discard(k)
        else:
            assert s.contains(k) == (k in ref)


# ---------- 706 design-hashmap ----------
def _hashmap():
    return _sol("706-design-hashmap", "design-hashmap", class_name="MyHashMap")


def test_hashmap_basic():
    m = _hashmap()
    m.put(1, 1)
    m.put(2, 2)
    assert m.get(1) == 1
    assert m.get(3) == -1
    m.put(2, 1)
    assert m.get(2) == 1
    m.remove(2)
    assert m.get(2) == -1
    m.remove(2)


def test_hashmap_zero_value_and_random():
    m = _hashmap()
    m.put(0, 0)
    assert m.get(0) == 0
    ref = {0: 0}
    rng = random.Random(706)
    for _ in range(3000):
        k = rng.choice([1009, 2018, 3027, rng.randint(0, 10**6)])
        op = rng.choice("pgr")
        if op == "p":
            v = rng.randint(0, 10**6)
            m.put(k, v)
            ref[k] = v
        elif op == "r":
            m.remove(k)
            ref.pop(k, None)
        else:
            assert m.get(k) == ref.get(k, -1)


# ---------- 709 to-lower-case ----------
def test_to_lower_case():
    f = _sol("709-to-lower-case", "to-lower-case").toLowerCase
    assert f("Hello") == "hello"
    assert f("here") == "here"
    assert f("LOVELY") == "lovely"
    assert f("") == ""
    assert f("@[`{ 09 ~Z") == "@[`{ 09 ~z"  # chars next to the A-Z range stay


def test_to_lower_case_all_ascii():
    f = _sol("709-to-lower-case", "to-lower-case").toLowerCase
    s = "".join(chr(i) for i in range(32, 127))
    assert f(s) == s.lower()


# ---------- 712 minimum-ascii-delete-sum ----------
def _brute_712(a, b):
    @lru_cache(None)
    def go(i, j):
        if i == len(a):
            return sum(map(ord, b[j:]))
        if j == len(b):
            return sum(map(ord, a[i:]))
        if a[i] == b[j]:
            return go(i + 1, j + 1)
        return min(ord(a[i]) + go(i + 1, j), ord(b[j]) + go(i, j + 1))

    return go(0, 0)


def test_min_ascii_delete_sum_examples():
    f = _sol("712-minimum-ascii-delete-sum-for-two-strings",
             "minimum-ascii-delete-sum-for-two-strings").minimumDeleteSum
    assert f("sea", "eat") == 231
    assert f("delete", "leet") == 403
    assert f("a", "a") == 0
    assert f("a", "b") == 97 + 98
    assert f("abc", "abc") == 0


def test_min_ascii_delete_sum_random():
    f = _sol("712-minimum-ascii-delete-sum-for-two-strings",
             "minimum-ascii-delete-sum-for-two-strings").minimumDeleteSum
    rng = random.Random(712)
    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 8)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(1, 8)))
        assert f(a, b) == _brute_712(a, b), (a, b)


# ---------- 714 best-time with fee ----------
def _brute_714(prices, fee):
    @lru_cache(None)
    def go(i, holding):
        if i == len(prices):
            return 0
        skip = go(i + 1, holding)
        if holding:
            return max(skip, prices[i] - fee + go(i + 1, False))
        return max(skip, -prices[i] + go(i + 1, True))

    return go(0, False)


def test_stock_fee_examples():
    f = _sol("714-best-time-to-buy-and-sell-stock-with-transaction-fee",
             "best-time-to-buy-and-sell-stock-with-transaction-fee").maxProfit
    assert f([1, 3, 2, 8, 4, 9], 2) == 8
    assert f([1, 3, 7, 5, 10, 3], 3) == 6
    assert f([5], 0) == 0
    assert f([5, 4, 3, 2, 1], 0) == 0
    assert f([1, 5], 10) == 0
    assert f([1, 2, 3, 4, 5], 0) == 4


def test_stock_fee_random():
    f = _sol("714-best-time-to-buy-and-sell-stock-with-transaction-fee",
             "best-time-to-buy-and-sell-stock-with-transaction-fee").maxProfit
    rng = random.Random(714)
    for _ in range(300):
        prices = [rng.randint(1, 20) for _ in range(rng.randint(1, 10))]
        fee = rng.randint(0, 8)
        assert f(prices, fee) == _brute_714(tuple(prices), fee), (prices, fee)


# ---------- 718 maximum-length-of-repeated-subarray ----------
def _brute_718(a, b):
    best = 0
    for i in range(len(a)):
        for j in range(len(b)):
            k = 0
            while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]:
                k += 1
            best = max(best, k)
    return best


def test_repeated_subarray_examples():
    f = _sol("718-maximum-length-of-repeated-subarray",
             "maximum-length-of-repeated-subarray").findLength
    assert f([1, 2, 3, 2, 1], [3, 2, 1, 4, 7]) == 3
    assert f([0] * 5, [0] * 5) == 5
    assert f([1], [2]) == 0
    assert f([1, 2], [2, 1]) == 1
    assert f([0, 1, 1, 1, 1], [1, 0, 1, 0, 1]) == 2


def test_repeated_subarray_random():
    f = _sol("718-maximum-length-of-repeated-subarray",
             "maximum-length-of-repeated-subarray").findLength
    rng = random.Random(718)
    for _ in range(300):
        a = [rng.randint(0, 3) for _ in range(rng.randint(1, 12))]
        b = [rng.randint(0, 3) for _ in range(rng.randint(1, 12))]
        assert f(a, b) == _brute_718(a, b), (a, b)


# ---------- 720 longest-word-in-dictionary ----------
def _brute_720(words):
    ws = set(words)
    ok = [w for w in words if all(w[:i] in ws for i in range(1, len(w)))]
    return min(ok, key=lambda w: (-len(w), w)) if ok else ""


def test_longest_word_examples():
    f = _sol("720-longest-word-in-dictionary", "longest-word-in-dictionary").longestWord
    assert f(["w", "wo", "wor", "worl", "world"]) == "world"
    assert f(["a", "banana", "app", "appl", "ap", "apply", "apple"]) == "apple"
    assert f(["abc", "bc"]) == ""
    assert f(["b", "a"]) == "a"
    assert f(["m", "mo", "moc", "moch", "mocha", "l", "la", "lat", "latt", "latte", "c", "ca", "cat"]) == "latte"


def test_longest_word_random():
    f = _sol("720-longest-word-in-dictionary", "longest-word-in-dictionary").longestWord
    rng = random.Random(720)
    for _ in range(300):
        words = list({"".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
                      for _ in range(rng.randint(1, 15))})
        rng.shuffle(words)
        assert f(words) == _brute_720(words), words


# ---------- 721 accounts-merge ----------
def _norm(res):
    return sorted(res)


def test_accounts_merge_examples():
    f = _sol("721-accounts-merge", "accounts-merge").accountsMerge
    a1 = [["John", "johnsmith@mail.com", "john_newyork@mail.com"],
          ["John", "johnsmith@mail.com", "john00@mail.com"],
          ["Mary", "mary@mail.com"],
          ["John", "johnnybravo@mail.com"]]
    assert _norm(f(a1)) == _norm([
        ["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"],
        ["Mary", "mary@mail.com"],
        ["John", "johnnybravo@mail.com"]])
    a2 = [["Gabe", "Gabe0@m.co", "Gabe3@m.co", "Gabe1@m.co"],
          ["Kevin", "Kevin3@m.co", "Kevin5@m.co", "Kevin0@m.co"]]
    assert _norm(f(a2)) == _norm([
        ["Gabe", "Gabe0@m.co", "Gabe1@m.co", "Gabe3@m.co"],
        ["Kevin", "Kevin0@m.co", "Kevin3@m.co", "Kevin5@m.co"]])


def test_accounts_merge_transitive_and_same_name_separate():
    f = _sol("721-accounts-merge", "accounts-merge").accountsMerge
    chain = [["A", "1"], ["A", "2", "3"], ["A", "1", "3"], ["A", "9"]]
    assert _norm(f(chain)) == _norm([["A", "1", "2", "3"], ["A", "9"]])
    # a chain only linked through a later account
    late = [["B", "x"], ["B", "y"], ["B", "x", "y"]]
    assert f(late) == [["B", "x", "y"]]
    # duplicate email within one account
    assert f([["C", "z", "z"]]) == [["C", "z"]]


def test_accounts_merge_random():
    f = _sol("721-accounts-merge", "accounts-merge").accountsMerge
    rng = random.Random(721)
    for _ in range(200):
        n = rng.randint(1, 8)
        accounts = [["N"] + [f"e{rng.randint(0, 9)}" for _ in range(rng.randint(1, 3))]
                    for _ in range(n)]
        # reference: repeated set merging
        groups = [set(a[1:]) for a in accounts]
        merged = True
        while merged:
            merged = False
            for i in range(len(groups)):
                for j in range(i + 1, len(groups)):
                    if groups[i] & groups[j]:
                        groups[i] |= groups.pop(j)
                        merged = True
                        break
                if merged:
                    break
        expected = _norm([["N"] + sorted(g) for g in groups])
        assert _norm(f(accounts)) == expected, accounts
