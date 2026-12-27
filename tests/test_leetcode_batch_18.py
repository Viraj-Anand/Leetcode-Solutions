import itertools
import random
from collections import Counter

from helpers import load_solution


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


# 130 ---------------------------------------------------------------
def test_surrounded_regions():
    sol = _sol("130-surrounded-regions", "surrounded-regions")
    b = [list(r) for r in ["XXXX", "XOOX", "XXOX", "XOXX"]]
    assert sol.solve(b) is None
    assert ["".join(r) for r in b] == ["XXXX", "XXXX", "XXXX", "XOXX"]
    b = [["X"]]
    sol.solve(b)
    assert b == [["X"]]
    b = [["O"]]
    sol.solve(b)
    assert b == [["O"]]
    b = [list("OOO"), list("OOO"), list("OOO")]
    sol.solve(b)
    assert b == [list("OOO")] * 3
    # large all-O board must not hit the recursion limit
    b = [["O"] * 200 for _ in range(200)]
    sol.solve(b)
    assert all(c == "O" for r in b for c in r)
    b = [["X"] * 5 for _ in range(5)]
    b[2][2] = "O"
    sol.solve(b)
    assert b[2][2] == "X"


# 332 ---------------------------------------------------------------
def test_reconstruct_itinerary():
    sol = _sol("332-reconstruct-itinerary", "reconstruct-itinerary")
    assert sol.findItinerary([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]) == \
        ["JFK", "MUC", "LHR", "SFO", "SJC"]
    assert sol.findItinerary([["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]) == \
        ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]
    assert sol.findItinerary([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]) == ["JFK", "NRT", "JFK", "KUL"]
    assert sol.findItinerary([["JFK", "AAA"]]) == ["JFK", "AAA"]


def test_reconstruct_itinerary_bruteforce():
    sol = _sol("332-reconstruct-itinerary", "reconstruct-itinerary")
    rng = random.Random(7)
    names = ["JFK", "AAA", "BBB", "CCC"]
    for _ in range(150):
        # build a guaranteed-valid itinerary by random walk from JFK
        tickets, cur = [], "JFK"
        for _ in range(rng.randint(1, 6)):
            nxt = rng.choice([x for x in names if x != cur])
            tickets.append([cur, nxt])
            cur = nxt
        rng.shuffle(tickets)
        best = None
        for perm in set(itertools.permutations(map(tuple, tickets))):
            if perm[0][0] != "JFK" or any(perm[i][1] != perm[i + 1][0] for i in range(len(perm) - 1)):
                continue
            route = ["JFK"] + [t[1] for t in perm]
            if best is None or route < best:
                best = route
        assert best is not None
        assert sol.findItinerary([list(t) for t in tickets]) == best


# 343 ---------------------------------------------------------------
def test_integer_break():
    sol = _sol("343-integer-break", "integer-break")
    assert sol.integerBreak(2) == 1
    assert sol.integerBreak(3) == 2
    assert sol.integerBreak(4) == 4
    assert sol.integerBreak(10) == 36
    assert sol.integerBreak(58) == 1549681956


def _break_brute(n):
    best = 0

    def rec(rem, prod, parts):
        nonlocal best
        if rem == 0:
            if parts >= 2:
                best = max(best, prod)
            return
        for p in range(1, rem + 1):
            rec(rem - p, prod * p, parts + 1)

    rec(n, 1, 0)
    return best


def test_integer_break_bruteforce():
    sol = _sol("343-integer-break", "integer-break")
    for n in range(2, 13):
        assert sol.integerBreak(n) == _break_brute(n)


# 350 ---------------------------------------------------------------
def test_intersect():
    sol = _sol("350-intersection-of-two-arrays-ii", "intersection-of-two-arrays-ii")
    assert sorted(sol.intersect([1, 2, 2, 1], [2, 2])) == [2, 2]
    assert sorted(sol.intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert sol.intersect([1], [2]) == []
    assert sorted(sol.intersect([0, 0, 0], [0])) == [0]
    a, b = [1, 1, 2], [1, 1, 1, 2, 2]
    assert sorted(sol.intersect(a, b)) == sorted(sol.intersect(b, a)) == [1, 1, 2]


def test_intersect_random():
    sol = _sol("350-intersection-of-two-arrays-ii", "intersection-of-two-arrays-ii")
    rng = random.Random(3)
    for _ in range(200):
        a = [rng.randint(0, 5) for _ in range(rng.randint(1, 12))]
        b = [rng.randint(0, 5) for _ in range(rng.randint(1, 12))]
        assert Counter(sol.intersect(a, b)) == Counter(a) & Counter(b)


# 399 ---------------------------------------------------------------
def test_calc_equation():
    sol = _sol("399-evaluate-division", "evaluate-division")
    got = sol.calcEquation([["a", "b"], ["b", "c"]], [2.0, 3.0],
                           [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]])
    assert got == [6.0, 0.5, -1.0, 1.0, -1.0]
    got = sol.calcEquation([["a", "b"], ["b", "c"], ["bc", "cd"]], [1.5, 2.5, 5.0],
                           [["a", "c"], ["c", "b"], ["bc", "cd"], ["cd", "bc"]])
    assert [round(x, 5) for x in got] == [3.75, 0.4, 5.0, 0.2]
    assert sol.calcEquation([["a", "b"]], [0.5], [["a", "b"], ["b", "a"], ["a", "c"], ["c", "c"]]) == \
        [0.5, 2.0, -1.0, -1.0]


def test_calc_equation_merging_components():
    sol = _sol("399-evaluate-division", "evaluate-division")
    # two components joined later; chains force path compression
    eq = [["a", "b"], ["c", "d"], ["e", "f"], ["b", "c"], ["d", "e"]]
    vals = [2.0, 3.0, 4.0, 5.0, 6.0]
    got = sol.calcEquation(eq, vals, [["a", "f"], ["f", "a"], ["a", "d"], ["e", "b"]])
    assert abs(got[0] - 2 * 5 * 3 * 6 * 4) < 1e-9
    assert abs(got[1] - 1 / got[0]) < 1e-12
    assert abs(got[2] - 2 * 5 * 3) < 1e-9
    assert abs(got[3] - 1 / (5 * 3 * 6)) < 1e-9


# 583 ---------------------------------------------------------------
def _lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a)):
        for j in range(len(b)):
            dp[i + 1][j + 1] = dp[i][j] + 1 if a[i] == b[j] else max(dp[i][j + 1], dp[i + 1][j])
    return dp[-1][-1]


def test_min_distance():
    sol = _sol("583-delete-operation-for-two-strings", "delete-operation-for-two-strings")
    assert sol.minDistance("sea", "eat") == 2
    assert sol.minDistance("leetcode", "etco") == 4
    assert sol.minDistance("a", "a") == 0
    assert sol.minDistance("a", "b") == 2
    assert sol.minDistance("abc", "") == 3
    assert sol.minDistance("", "xyz") == 3
    assert sol.minDistance("abcd", "abcd") == 0


def test_min_distance_random():
    sol = _sol("583-delete-operation-for-two-strings", "delete-operation-for-two-strings")
    rng = random.Random(11)
    for _ in range(200):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        assert sol.minDistance(a, b) == len(a) + len(b) - 2 * _lcs(a, b)
        assert sol.minDistance(a, b) == sol.minDistance(b, a)


# 673 ---------------------------------------------------------------
def test_find_number_of_lis():
    sol = _sol("673-number-of-longest-increasing-subsequence", "number-of-longest-increasing-subsequence")
    assert sol.findNumberOfLIS([1, 3, 5, 4, 7]) == 2
    assert sol.findNumberOfLIS([2, 2, 2, 2, 2]) == 5
    assert sol.findNumberOfLIS([1]) == 1
    assert sol.findNumberOfLIS([5, 4, 3, 2, 1]) == 5
    assert sol.findNumberOfLIS([1, 2, 3, 4]) == 1
    assert sol.findNumberOfLIS([1, 2, 4, 3, 5, 4, 7, 2]) == 3


def test_find_number_of_lis_bruteforce():
    sol = _sol("673-number-of-longest-increasing-subsequence", "number-of-longest-increasing-subsequence")
    rng = random.Random(5)
    for _ in range(150):
        nums = [rng.randint(-3, 5) for _ in range(rng.randint(1, 10))]
        best, cnt = 0, 0
        for mask in range(1, 1 << len(nums)):
            sub = [nums[i] for i in range(len(nums)) if mask >> i & 1]
            if all(x < y for x, y in zip(sub, sub[1:])):
                if len(sub) > best:
                    best, cnt = len(sub), 1
                elif len(sub) == best:
                    cnt += 1
        assert sol.findNumberOfLIS(nums) == cnt


# 678 ---------------------------------------------------------------
def _valid_brute(s):
    if "*" not in s:
        bal = 0
        for ch in s:
            bal += 1 if ch == "(" else -1
            if bal < 0:
                return False
        return bal == 0
    i = s.index("*")
    return any(_valid_brute(s[:i] + r + s[i + 1:]) for r in ("(", ")", ""))


def test_check_valid_string():
    sol = _sol("678-valid-parenthesis-string", "valid-parenthesis-string")
    assert sol.checkValidString("()") is True
    assert sol.checkValidString("(*)") is True
    assert sol.checkValidString("(*))") is True
    assert sol.checkValidString("*") is True
    assert sol.checkValidString(")(") is False
    assert sol.checkValidString("*)(") is False  # a leading star cannot fix a trailing '('
    assert sol.checkValidString("(") is False
    assert sol.checkValidString("((*") is False
    assert sol.checkValidString("(((((*(()((((*((**(((()()*)()()()*((((**)())*)*)))))))(())(()))())((*()()(((()((()*(())*(()**)()(())")is False


def test_check_valid_string_bruteforce():
    sol = _sol("678-valid-parenthesis-string", "valid-parenthesis-string")
    for n in range(1, 8):
        for t in itertools.product("()*", repeat=n):
            s = "".join(t)
            assert sol.checkValidString(s) == _valid_brute(s), s
