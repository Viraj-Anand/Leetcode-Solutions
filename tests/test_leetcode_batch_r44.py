"""Tests for the r44 batch (462, 464, 467, 468, 472, 473, 474, 475)."""
import itertools
import random
from functools import lru_cache

from helpers import load_solution


def _p(folder):
    return f"{folder}/{folder.split('-', 1)[1]}.py"


def test_min_moves_2():
    s = load_solution(_p("462-minimum-moves-to-equal-array-elements-ii"))
    assert s.minMoves2([1, 2, 3]) == 2
    assert s.minMoves2([1, 10, 2, 9]) == 16
    assert s.minMoves2([5]) == 0
    rnd = random.Random(1)
    for _ in range(100):
        a = [rnd.randint(-20, 20) for _ in range(rnd.randint(1, 8))]
        best = min(sum(abs(x - t) for x in a) for t in range(-20, 21))
        assert s.minMoves2(a) == best


def _brute_win(n, total):
    @lru_cache(None)
    def go(used, rem):
        for i in range(n):
            if not used >> i & 1 and (i + 1 >= rem or not go(used | 1 << i, rem - i - 1)):
                return True
        return False

    if total <= 0:
        return True
    if n * (n + 1) // 2 < total:
        return False
    return go(0, total)


def test_can_i_win():
    s = load_solution(_p("464-can-i-win"))
    assert s.canIWin(10, 11) is False
    assert s.canIWin(10, 0) is True
    assert s.canIWin(10, 1) is True
    assert s.canIWin(4, 6) is True
    assert s.canIWin(5, 50) is False
    for n in range(1, 9):
        for t in range(0, 40):
            assert s.canIWin(n, t) == _brute_win(n, t)


def test_wraparound():
    s = load_solution(_p("467-unique-substrings-in-wraparound-string"))
    assert s.findSubstringInWraproundString("a") == 1
    assert s.findSubstringInWraproundString("cac") == 2
    assert s.findSubstringInWraproundString("zab") == 6
    rnd = random.Random(2)
    base = "abcdefghijklmnopqrstuvwxyz" * 3
    for _ in range(100):
        t = "".join(rnd.choice("abcxyz") for _ in range(rnd.randint(1, 10)))
        subs = {t[i:j] for i in range(len(t)) for j in range(i + 1, len(t) + 1)}
        assert s.findSubstringInWraproundString(t) == sum(x in base for x in subs)


def test_valid_ip():
    s = load_solution(_p("468-validate-ip-address"))
    f = s.validIPAddress
    assert f("172.16.254.1") == "IPv4"
    assert f("2001:0db8:85a3:0:0:8A2E:0370:7334") == "IPv6"
    assert f("256.256.256.256") == "Neither"
    assert f("192.168.01.1") == "Neither"
    assert f("192.168.1.00") == "Neither"
    assert f("192.168@1.1") == "Neither"
    assert f("1.1.1.1.") == "Neither"
    assert f("0.0.0.0") == "IPv4"
    assert f("2001:db8:85a3:0::8a2E:0370:7334") == "Neither"
    assert f("02001:0db8:85a3:0000:0000:8a2e:0370:7334") == "Neither"
    assert f("1e1.4.5.6") == "Neither"
    assert f("") == "Neither"
    assert f("1:2:3:4:5:6:7:g") == "Neither"


def test_concatenated_words():
    s = load_solution(_p("472-concatenated-words"))
    words = ["cat", "cats", "catsdogcats", "dog", "dogcatsdog", "hippopotamuses", "rat", "ratcatdogcat"]
    assert sorted(s.findAllConcatenatedWordsInADict(words)) == ["catsdogcats", "dogcatsdog", "ratcatdogcat"]
    assert s.findAllConcatenatedWordsInADict(["cat", "dog", "catdog"]) == ["catdog"]
    assert s.findAllConcatenatedWordsInADict(["a"]) == []
    assert sorted(s.findAllConcatenatedWordsInADict(["a", "aa", "aaa"])) == ["aa", "aaa"]


def _brute_square(m):
    total = sum(m)
    if total % 4 or len(m) < 4:
        return False
    for assign in itertools.product(range(4), repeat=len(m)):
        sums = [0] * 4
        for x, a in zip(m, assign):
            sums[a] += x
        if sums == [total // 4] * 4:
            return True
    return False


def test_matchsticks():
    s = load_solution(_p("473-matchsticks-to-square"))
    assert s.makesquare([1, 1, 2, 2, 2]) is True
    assert s.makesquare([3, 3, 3, 3, 4]) is False
    assert s.makesquare([5]) is False
    rnd = random.Random(3)
    for _ in range(60):
        m = [rnd.randint(1, 4) for _ in range(rnd.randint(1, 8))]
        assert s.makesquare(m) == _brute_square(m)


def test_ones_and_zeroes():
    s = load_solution(_p("474-ones-and-zeroes"))
    assert s.findMaxForm(["10", "0001", "111001", "1", "0"], 5, 3) == 4
    assert s.findMaxForm(["10", "0", "1"], 1, 1) == 2
    rnd = random.Random(4)
    for _ in range(60):
        strs = ["".join(rnd.choice("01") for _ in range(rnd.randint(1, 4))) for _ in range(rnd.randint(1, 7))]
        m, n = rnd.randint(1, 5), rnd.randint(1, 5)
        best = 0
        for mask in range(1 << len(strs)):
            ch = [x for i, x in enumerate(strs) if mask >> i & 1]
            if sum(x.count("0") for x in ch) <= m and sum(x.count("1") for x in ch) <= n:
                best = max(best, len(ch))
        assert s.findMaxForm(strs, m, n) == best


def test_heaters():
    s = load_solution(_p("475-heaters"))
    assert s.findRadius([1, 2, 3], [2]) == 1
    assert s.findRadius([1, 2, 3, 4], [1, 4]) == 1
    assert s.findRadius([1, 5], [2]) == 3
    rnd = random.Random(5)
    for _ in range(100):
        h = [rnd.randint(1, 30) for _ in range(rnd.randint(1, 8))]
        t = [rnd.randint(1, 30) for _ in range(rnd.randint(1, 5))]
        assert s.findRadius(h, t) == max(min(abs(x - y) for y in t) for x in h)
