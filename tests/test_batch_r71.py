"""Tests for 854-860 (852 already lives in 882-peak-index-in-a-mountain-array)."""
import random
from collections import deque
from fractions import Fraction
from itertools import combinations

from helpers import load_solution


def _sol(folder, slug, *args, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=class_name)


def test_854():
    s = _sol("854-k-similar-strings", "k-similar-strings")
    assert s.kSimilarity("ab", "ba") == 1
    assert s.kSimilarity("abc", "bca") == 2
    assert s.kSimilarity("abc", "abc") == 0

    def brute(a, b):
        seen, dq = {a}, deque([(a, 0)])
        while dq:
            cur, d = dq.popleft()
            if cur == b:
                return d
            for i in range(len(cur)):
                for j in range(i + 1, len(cur)):
                    n = list(cur)
                    n[i], n[j] = n[j], n[i]
                    n = "".join(n)
                    if n not in seen:
                        seen.add(n)
                        dq.append((n, d + 1))

    rng = random.Random(854)
    for _ in range(60):
        a = [rng.choice("abc") for _ in range(rng.randint(1, 7))]
        b = a[:]
        rng.shuffle(b)
        a, b = "".join(a), "".join(b)
        assert s.kSimilarity(a, b) == brute(a, b)


def test_855():
    # LeetCode example
    r = _sol("855-exam-room", "exam-room", 10, class_name="ExamRoom")
    assert [r.seat(), r.seat(), r.seat(), r.seat()] == [0, 9, 4, 2]
    r.leave(4)
    assert r.seat() == 5

    def ref_seat(n, occ):
        if not occ:
            return 0
        best, pos = -1, 0
        for c in range(n):
            if c in occ:
                continue
            d = min(abs(c - o) for o in occ)
            if d > best:
                best, pos = d, c
        return pos

    rng = random.Random(855)
    for _ in range(40):
        n = rng.randint(1, 12)
        r = _sol("855-exam-room", "exam-room", n, class_name="ExamRoom")
        occ = set()
        for _ in range(40):
            if occ and (len(occ) == n or rng.random() < 0.35):
                p = rng.choice(sorted(occ))
                occ.remove(p)
                r.leave(p)
            else:
                exp = ref_seat(n, occ)
                assert r.seat() == exp
                occ.add(exp)


def test_856():
    s = _sol("856-score-of-parentheses", "score-of-parentheses")
    assert s.scoreOfParentheses("()") == 1
    assert s.scoreOfParentheses("(())") == 2
    assert s.scoreOfParentheses("()()") == 2
    assert s.scoreOfParentheses("(()(()))") == 6

    def gen(k, rng):
        out, opened, closed = [], 0, 0
        while closed < k:
            if opened < k and (opened == closed or rng.random() < 0.5):
                out.append("(")
                opened += 1
            else:
                out.append(")")
                closed += 1
        return "".join(out)

    def ref(t):  # recursive definition
        def go(i):  # parse a sequence starting at i until an unmatched ')'
            total = 0
            while i < len(t) and t[i] == "(":
                if t[i + 1] == ")":
                    total += 1
                    i += 2
                else:
                    inner, i = go(i + 1)
                    total += 2 * inner
                    i += 1
            return total, i
        return go(0)[0]

    rng = random.Random(856)
    for _ in range(100):
        t = gen(rng.randint(1, 12), rng)
        assert s.scoreOfParentheses(t) == ref(t)


def test_857():
    s = _sol("857-minimum-cost-to-hire-k-workers", "minimum-cost-to-hire-k-workers")
    assert abs(s.mincostToHireWorkers([10, 20, 5], [70, 50, 30], 2) - 105.0) < 1e-5
    assert abs(s.mincostToHireWorkers([3, 1, 10, 10, 1], [4, 8, 2, 2, 7], 3) - 30.66667) < 1e-4

    def brute(q, w, k):
        best = None
        for g in combinations(range(len(q)), k):
            ratio = max(Fraction(w[i], q[i]) for i in g)
            cost = ratio * sum(q[i] for i in g)
            best = cost if best is None or cost < best else best
        return float(best)

    rng = random.Random(857)
    for _ in range(80):
        n = rng.randint(1, 8)
        k = rng.randint(1, n)
        q = [rng.randint(1, 20) for _ in range(n)]
        w = [rng.randint(1, 50) for _ in range(n)]
        assert abs(s.mincostToHireWorkers(q, w, k) - brute(q, w, k)) < 1e-6


def test_858():
    s = _sol("858-mirror-reflection", "mirror-reflection")
    assert s.mirrorReflection(2, 1) == 2
    assert s.mirrorReflection(3, 1) == 1

    for p in range(1, 40):
        for q in range(1, p + 1):
            # unfolded ray: after t wall-widths its height is t*q; a corner is hit when t*q % p == 0
            t = 1
            while (t * q) % p:
                t += 1
            h = t * q // p  # room-heights climbed
            east = t % 2 == 1  # odd number of widths -> east wall, else west wall
            top = h % 2 == 1
            exp = (1 if top else 0) if east else 2
            assert s.mirrorReflection(p, q) == exp, (p, q)


def test_859():
    s = _sol("859-buddy-strings", "buddy-strings")
    assert s.buddyStrings("ab", "ba") is True
    assert s.buddyStrings("ab", "ab") is False
    assert s.buddyStrings("aa", "aa") is True
    assert s.buddyStrings("a", "a") is False
    assert s.buddyStrings("ab", "abc") is False

    def brute(a, b):
        if len(a) != len(b):
            return False
        for i in range(len(a)):
            for j in range(i + 1, len(a)):
                t = list(a)
                t[i], t[j] = t[j], t[i]
                if "".join(t) == b:
                    return True
        return False

    rng = random.Random(859)
    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 6)))
        b = "".join(rng.choice("abc") for _ in range(len(a) + rng.choice([0, 0, 0, 1])))
        if rng.random() < 0.4 and len(a) > 1:
            t = list(a)
            i, j = rng.sample(range(len(a)), 2)
            t[i], t[j] = t[j], t[i]
            b = "".join(t)
        assert s.buddyStrings(a, b) == brute(a, b), (a, b)


def test_860():
    s = _sol("860-lemonade-change", "lemonade-change")
    assert s.lemonadeChange([5, 5, 5, 10, 20]) is True
    assert s.lemonadeChange([5, 5, 10, 10, 20]) is False
    assert s.lemonadeChange([10]) is False

    def brute(bills, fives=0, tens=0):  # tries every legal way to give change
        if not bills:
            return True
        b, rest = bills[0], bills[1:]
        if b == 5:
            return brute(rest, fives + 1, tens)
        if b == 10:
            return fives >= 1 and brute(rest, fives - 1, tens + 1)
        if tens >= 1 and fives >= 1 and brute(rest, fives - 1, tens - 1):
            return True
        return fives >= 3 and brute(rest, fives - 3, tens)

    rng = random.Random(860)
    for _ in range(300):
        bills = [rng.choice([5, 5, 10, 20]) for _ in range(rng.randint(1, 12))]
        assert s.lemonadeChange(bills) == brute(bills), bills
