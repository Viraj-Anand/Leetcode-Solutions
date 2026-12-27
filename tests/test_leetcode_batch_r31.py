import itertools
import random

from helpers import load_solution


def test_reverse_bits():
    f = load_solution("190-reverse-bits/reverse-bits.py").reverseBits
    assert f(43261596) == 964176192
    assert f(2147483644) == 1073741822
    assert f(0) == 0
    assert f(1) == 2**31
    assert f(2**32 - 1) == 2**32 - 1
    for n in (0, 5, 12345, 2**31, 2**32 - 2):
        assert f(f(n)) == n
        assert f(n) == int(format(n, "032b")[::-1], 2)


def test_bitwise_and_of_numbers_range():
    f = load_solution("201-bitwise-and-of-numbers-range/bitwise-and-of-numbers-range.py").rangeBitwiseAnd
    assert f(5, 7) == 4
    assert f(0, 0) == 0
    assert f(1, 2147483647) == 0
    assert f(2147483647, 2147483647) == 2147483647
    for left in range(0, 40):
        for right in range(left, 70):
            expected = left
            for x in range(left, right + 1):
                expected &= x
            assert f(left, right) == expected


def test_count_primes():
    f = load_solution("204-count-primes/count-primes.py").countPrimes
    assert [f(n) for n in (0, 1, 2, 3, 4, 5, 10, 11, 12)] == [0, 0, 0, 1, 2, 2, 4, 4, 5]
    assert f(100) == 25
    assert f(1000) == 168
    assert f(10**6) == 78498
    for n in range(0, 200):
        assert f(n) == sum(all(p % d for d in range(2, p)) for p in range(2, n))


def test_isomorphic_strings():
    f = load_solution("205-isomorphic-strings/isomorphic-strings.py").isIsomorphic
    assert f("egg", "add") is True
    assert f("foo", "bar") is False
    assert f("paper", "title") is True
    assert f("badc", "baba") is False  # two chars map to the same char
    assert f("ab", "aa") is False
    assert f("a", "a") is True
    assert f("", "") is True


def test_word_dictionary():
    wd = load_solution("211-design-add-and-search-words-data-structure/design-add-and-search-words-data-structure.py",
                       class_name="WordDictionary")
    assert wd.search("a") is False
    for w in ("bad", "dad", "mad"):
        wd.addWord(w)
    assert [wd.search(q) for q in ("pad", "bad", ".ad", "b..")] == [False, True, True, True]
    assert wd.search("b.") is False and wd.search("....") is False and wd.search("...") is True
    assert wd.search("ba") is False  # prefix is not a word
    wd.addWord("ba")
    assert wd.search("ba") is True and wd.search("..") is True


def test_shortest_palindrome():
    f = load_solution("214-shortest-palindrome/shortest-palindrome.py").shortestPalindrome
    assert f("aacecaaa") == "aaacecaaa"
    assert f("abcd") == "dcbabcd"
    assert f("") == ""
    assert f("a") == "a"
    assert f("aba") == "aba"
    assert f("aaaa") == "aaaa"
    rng = random.Random(7)
    for _ in range(300):
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 10)))
        got = f(s)
        assert got == got[::-1] and got.endswith(s)
        brute = next(s[::-1][:k] + s for k in range(len(s) + 1) if (s[::-1][:k] + s) == (s[::-1][:k] + s)[::-1])
        assert got == brute
    assert f("a" * 50000) == "a" * 50000
    assert f("ab" * 25000) == "b" + "ab" * 25000


def test_combination_sum_iii():
    f = load_solution("216-combination-sum-iii/combination-sum-iii.py").combinationSum3
    norm = lambda r: sorted(map(sorted, r))
    assert norm(f(3, 7)) == [[1, 2, 4]]
    assert norm(f(3, 9)) == [[1, 2, 6], [1, 3, 5], [2, 3, 4]]
    assert f(4, 1) == []
    assert f(2, 18) == []
    assert norm(f(9, 45)) == [list(range(1, 10))]
    for k in range(2, 10):
        for n in range(1, 61):
            expected = [list(c) for c in itertools.combinations(range(1, 10), k) if sum(c) == n]
            assert norm(f(k, n)) == expected


def skyline_brute(buildings):
    xs = sorted({x for l, r, _ in buildings for x in (l, r)})
    res = []
    for x in xs:
        h = max((hh for l, r, hh in buildings if l <= x < r), default=0)
        if not res or res[-1][1] != h:
            res.append([x, h])
    return res


def test_the_skyline_problem():
    f = load_solution("218-the-skyline-problem/the-skyline-problem.py").getSkyline
    assert f([[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]) == \
        [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
    assert f([[0, 2, 3], [2, 5, 3]]) == [[0, 3], [5, 0]]
    assert f([[1, 2, 1]]) == [[1, 1], [2, 0]]
    assert f([[1, 5, 3], [1, 5, 3]]) == [[1, 3], [5, 0]]
    assert f([[1, 10, 5], [2, 3, 5]]) == [[1, 5], [10, 0]]
    rng = random.Random(3)
    for _ in range(300):
        b = []
        for _ in range(rng.randint(1, 8)):
            l = rng.randint(0, 15)
            b.append([l, l + rng.randint(1, 8), rng.randint(1, 10)])
        b.sort(key=lambda x: x[0])
        assert f(b) == skyline_brute(b)
