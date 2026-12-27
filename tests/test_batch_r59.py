"""Tests for batch r59: 722, 726, 729, 731, 733, 735, 738, 740."""
import copy
import random
import re
from collections import Counter
from functools import lru_cache

from helpers import load_solution


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


# ---------- 722 remove-comments ----------
def _rc():
    return _sol("722-remove-comments", "remove-comments")


def test_remove_comments_examples():
    s = _rc()
    src = ["/*Test program */", "int main()", "{ ", "  // variable declaration ",
           "int a, b, c;", "/* This is a test", "   multiline  ", "   comment for ",
           "   testing */", "a = b + c;", "}"]
    assert s.removeComments(src) == ["int main()", "{ ", "  ", "int a, b, c;", "a = b + c;", "}"]
    assert s.removeComments(["a/*comment", "line", "more_comment*/b"]) == ["ab"]


def test_remove_comments_edges():
    s = _rc()
    assert s.removeComments(["/*/ x */ y"]) == [" y"]
    assert s.removeComments(["a//b/*c", "d"]) == ["a", "d"]
    assert s.removeComments(["/* // */x"]) == ["x"]
    assert s.removeComments(["//only"]) == []
    assert s.removeComments(["a/**/b"]) == ["ab"]


def test_remove_comments_random_vs_regex():
    s = _rc()
    rng = random.Random(59)
    for _ in range(300):
        lines = ["".join(rng.choice("ab/* ") for _ in range(rng.randint(0, 8)))
                 for _ in range(rng.randint(1, 5))]
        text = "\n".join(lines)
        out = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)
        # regex alternation picks the leftmost match, same as the scanner
        if "/*" in out:
            continue  # unterminated block comment: invalid input per the problem
        expected = [l for l in out.split("\n") if l]
        assert s.removeComments(lines) == expected, lines


# ---------- 726 number-of-atoms ----------
def _atoms():
    return _sol("726-number-of-atoms", "number-of-atoms")


def test_atoms_examples():
    s = _atoms()
    assert s.countOfAtoms("H2O") == "H2O"
    assert s.countOfAtoms("Mg(OH)2") == "H2MgO2"
    assert s.countOfAtoms("K4(ON(SO3)2)2") == "K4N2O14S4"
    assert s.countOfAtoms("H") == "H"
    assert s.countOfAtoms("Be32") == "Be32"
    assert s.countOfAtoms("((H)2)3") == "H6"
    assert s.countOfAtoms("(H)(H)") == "H2"


def _ref_atoms(f):
    def parse(i):
        cnt = Counter()
        while i < len(f) and f[i] != ")":
            if f[i] == "(":
                sub, i = parse(i + 1)
                j = i
                while j < len(f) and f[j].isdigit():
                    j += 1
                m = int(f[i:j] or 1)
                i = j
                for k, v in sub.items():
                    cnt[k] += v * m
            else:
                j = i + 1
                while j < len(f) and f[j].islower():
                    j += 1
                name = f[i:j]
                k = j
                while k < len(f) and f[k].isdigit():
                    k += 1
                cnt[name] += int(f[j:k] or 1)
                i = k
        return cnt, i + 1
    c, _ = parse(0)
    return "".join(k + (str(v) if v > 1 else "") for k, v in sorted(c.items()))


def test_atoms_random():
    s = _atoms()
    rng = random.Random(7)
    names = ["H", "He", "O", "Mg", "Fe", "Uuo"]

    def gen(d):
        out = ""
        for _ in range(rng.randint(1, 3)):
            if d < 3 and rng.random() < 0.4:
                out += "(" + gen(d + 1) + ")" + (str(rng.randint(2, 4)) if rng.random() < .7 else "")
            else:
                out += rng.choice(names) + (str(rng.randint(2, 12)) if rng.random() < .5 else "")
        return out
    for _ in range(200):
        f = gen(0)
        assert s.countOfAtoms(f) == _ref_atoms(f), f


# ---------- 729 my-calendar-i ----------
def test_calendar_i_example():
    c = _sol("729-my-calendar-i", "my-calendar-i", class_name="MyCalendar")
    assert c.book(10, 20) is True
    assert c.book(15, 25) is False
    assert c.book(20, 30) is True
    assert c.book(5, 10) is True
    assert c.book(0, 100) is False
    assert c.book(30, 31) is True


def test_calendar_i_random():
    rng = random.Random(1)
    for _ in range(30):
        c = _sol("729-my-calendar-i", "my-calendar-i", class_name="MyCalendar")
        booked = []
        for _ in range(100):
            a = rng.randint(0, 80)
            b = rng.randint(a + 1, a + 15)
            exp = all(b <= s or e <= a for s, e in booked)
            assert c.book(a, b) is exp
            if exp:
                booked.append((a, b))


# ---------- 731 my-calendar-ii ----------
def test_calendar_ii_example():
    c = _sol("731-my-calendar-ii", "my-calendar-ii", class_name="MyCalendarTwo")
    res = [c.book(*p) for p in [(10, 20), (50, 60), (10, 40), (5, 15), (5, 10), (25, 55)]]
    assert res == [True, True, True, False, True, True]


def test_calendar_ii_random():
    rng = random.Random(2)
    for _ in range(30):
        c = _sol("731-my-calendar-ii", "my-calendar-ii", class_name="MyCalendarTwo")
        booked = []
        for _ in range(80):
            a = rng.randint(0, 40)
            b = rng.randint(a + 1, a + 10)
            ok = all(sum(s <= t < e for s, e in booked) + 1 <= 2 for t in range(a, b))
            assert c.book(a, b) is ok
            if ok:
                booked.append((a, b))


# ---------- 733 flood-fill ----------
def _ff():
    return _sol("733-flood-fill", "flood-fill")


def test_flood_fill_examples():
    s = _ff()
    assert s.floodFill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
    assert s.floodFill([[0, 0, 0], [0, 0, 0]], 0, 0, 0) == [[0, 0, 0], [0, 0, 0]]
    assert s.floodFill([[5]], 0, 0, 1) == [[1]]


def test_flood_fill_random():
    s = _ff()
    rng = random.Random(3)
    for _ in range(200):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        g = [[rng.randint(0, 2) for _ in range(n)] for _ in range(m)]
        sr, sc, col = rng.randrange(m), rng.randrange(n), rng.randint(0, 3)
        old = g[sr][sc]
        seen, st = {(sr, sc)}, [(sr, sc)]
        while st:
            r, c = st.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and g[nr][nc] == old:
                    seen.add((nr, nc))
                    st.append((nr, nc))
        exp = copy.deepcopy(g)
        for r, c in seen:
            exp[r][c] = col
        assert s.floodFill(copy.deepcopy(g), sr, sc, col) == exp


# ---------- 735 asteroid-collision ----------
def _ac():
    return _sol("735-asteroid-collision", "asteroid-collision")


def test_asteroid_examples():
    s = _ac()
    assert s.asteroidCollision([5, 10, -5]) == [5, 10]
    assert s.asteroidCollision([8, -8]) == []
    assert s.asteroidCollision([10, 2, -5]) == [10]
    assert s.asteroidCollision([-2, -1, 1, 2]) == [-2, -1, 1, 2]
    assert s.asteroidCollision([1, -2, -2, -2]) == [-2, -2, -2]


def test_asteroid_random():
    s = _ac()
    rng = random.Random(4)
    for _ in range(300):
        a = [rng.choice([-1, 1]) * rng.randint(1, 6) for _ in range(rng.randint(2, 10))]
        # naive simulation: repeatedly resolve the leftmost adjacent (+,-) pair
        cur = list(a)
        while True:
            for i in range(len(cur) - 1):
                if cur[i] > 0 > cur[i + 1]:
                    x, y = cur[i], cur[i + 1]
                    if x > -y:
                        del cur[i + 1]
                    elif x < -y:
                        del cur[i]
                    else:
                        del cur[i:i + 2]
                    break
            else:
                break
        assert s.asteroidCollision(a) == cur, a


# ---------- 738 monotone-increasing-digits ----------
def test_monotone_examples():
    s = _sol("738-monotone-increasing-digits", "monotone-increasing-digits")
    assert s.monotoneIncreasingDigits(10) == 9
    assert s.monotoneIncreasingDigits(1234) == 1234
    assert s.monotoneIncreasingDigits(332) == 299
    assert s.monotoneIncreasingDigits(0) == 0
    assert s.monotoneIncreasingDigits(100) == 99
    assert s.monotoneIncreasingDigits(1000000000) == 999999999


def test_monotone_exhaustive():
    s = _sol("738-monotone-increasing-digits", "monotone-increasing-digits")
    best = 0
    for n in range(0, 20001):
        d = str(n)
        if all(x <= y for x, y in zip(d, d[1:])):
            best = n
        assert s.monotoneIncreasingDigits(n) == best, n


# ---------- 740 delete-and-earn ----------
def _de():
    return _sol("740-delete-and-earn", "delete-and-earn")


def test_delete_earn_examples():
    s = _de()
    assert s.deleteAndEarn([3, 4, 2]) == 6
    assert s.deleteAndEarn([2, 2, 3, 3, 3, 4]) == 9
    assert s.deleteAndEarn([1]) == 1
    assert s.deleteAndEarn([1, 3, 5]) == 9


def test_delete_earn_random():
    s = _de()
    rng = random.Random(5)
    for _ in range(300):
        nums = [rng.randint(1, 8) for _ in range(rng.randint(1, 10))]
        cnt = tuple(sorted(Counter(nums).items()))

        @lru_cache(maxsize=None)
        def go(state):
            best = 0
            for i, (v, c) in enumerate(state):
                rest = tuple((u, k) for u, k in state if abs(u - v) > 1 and u != v)
                rest_same = tuple((u, k) for u, k in state if abs(u - v) > 1)
                best = max(best, v * c + go(rest_same))
            return best
        assert s.deleteAndEarn(nums) == go(cnt), nums
