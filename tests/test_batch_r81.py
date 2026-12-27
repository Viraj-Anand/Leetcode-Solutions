"""Tests for batch r81: 939, ..., 946."""
import itertools
import random

from helpers import load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py", class_name="Solution")


def test_939():
    s = sol("939-minimum-area-rectangle", "minimum-area-rectangle")
    assert s.minAreaRect([[1, 1], [1, 3], [3, 1], [3, 3], [2, 2]]) == 4
    assert s.minAreaRect([[1, 1], [1, 3], [3, 1], [3, 3], [4, 1], [4, 3]]) == 2
    assert s.minAreaRect([[0, 0], [1, 1]]) == 0
    rng = random.Random(1)
    for _ in range(100):
        pts = list({(rng.randint(0, 5), rng.randint(0, 5)) for _ in range(rng.randint(1, 12))})
        ps = set(pts)
        best = 0
        for (a, b), (c, d) in itertools.combinations(pts, 2):
            if a != c and b != d and (a, d) in ps and (c, b) in ps:
                area = abs(a - c) * abs(b - d)
                best = area if best == 0 else min(best, area)
        assert s.minAreaRect([list(p) for p in pts]) == best


def test_940():
    s = sol("940-distinct-subsequences-ii", "distinct-subsequences-ii")
    assert s.distinctSubseqII("abc") == 7
    assert s.distinctSubseqII("aba") == 6
    assert s.distinctSubseqII("aaa") == 3
    rng = random.Random(2)
    for _ in range(100):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        subs = {"".join(c) for r in range(1, len(t) + 1) for c in itertools.combinations(t, r)}
        assert s.distinctSubseqII(t) == len(subs)
    assert 0 <= s.distinctSubseqII("abcdefghij" * 200) < 10**9 + 7


def test_941():
    s = sol("941-valid-mountain-array", "valid-mountain-array")
    assert not s.validMountainArray([2, 1])
    assert not s.validMountainArray([3, 5, 5])
    assert s.validMountainArray([0, 3, 2, 1])
    assert not s.validMountainArray([1, 2, 3])
    assert not s.validMountainArray([3, 2, 1])
    rng = random.Random(3)
    for _ in range(200):
        a = [rng.randint(0, 4) for _ in range(rng.randint(1, 7))]
        exp = any(
            len(a) >= 3 and 0 < i < len(a) - 1
            and all(a[k] < a[k + 1] for k in range(i))
            and all(a[k] > a[k + 1] for k in range(i, len(a) - 1))
            for i in range(len(a))
        )
        assert s.validMountainArray(a) == exp


def test_942():
    s = sol("942-di-string-match", "di-string-match")
    rng = random.Random(4)
    for t in ["IDID", "III", "DDI", "D", "I"] + [
        "".join(rng.choice("ID") for _ in range(rng.randint(1, 12))) for _ in range(50)
    ]:
        p = s.diStringMatch(t)
        assert sorted(p) == list(range(len(t) + 1))
        for i, ch in enumerate(t):
            assert (p[i] < p[i + 1]) == (ch == "I")


def test_943():
    s = sol("943-find-the-shortest-superstring", "find-the-shortest-superstring")
    assert len(s.shortestSuperstring(["alex", "loves", "leetcode"])) == 17
    w = ["catg", "ctaagt", "gcta", "ttca", "atgcatc"]
    r = s.shortestSuperstring(w)
    assert len(r) == 16 and all(x in r for x in w)

    def brute(words):
        best = None
        for perm in itertools.permutations(words):
            cur = perm[0]
            for nxt in perm[1:]:
                k = next(k for k in range(min(len(cur), len(nxt)), -1, -1) if cur.endswith(nxt[:k]))
                cur += nxt[k:]
            if best is None or len(cur) < best:
                best = len(cur)
        return best

    rng = random.Random(5)
    for _ in range(60):
        words = list({"".join(rng.choice("abc") for _ in range(rng.randint(2, 4))) for _ in range(rng.randint(1, 5))})
        words = [x for x in words if not any(x != y and x in y for y in words)]
        r = s.shortestSuperstring(words)
        assert all(x in r for x in words)
        assert len(r) == brute(words)


def test_944():
    s = sol("944-delete-columns-to-make-sorted", "delete-columns-to-make-sorted")
    assert s.minDeletionSize(["cba", "daf", "ghi"]) == 1
    assert s.minDeletionSize(["a", "b"]) == 0
    assert s.minDeletionSize(["zyx", "wvu", "tsr"]) == 3
    assert s.minDeletionSize(["abc"]) == 0


def test_945():
    s = sol("945-minimum-increment-to-make-array-unique", "minimum-increment-to-make-array-unique")
    assert s.minIncrementForUnique([1, 2, 2]) == 1
    assert s.minIncrementForUnique([3, 2, 1, 2, 1, 7]) == 6
    assert s.minIncrementForUnique([]) == 0
    assert s.minIncrementForUnique([5]) == 0
    rng = random.Random(6)
    for _ in range(100):
        a = [rng.randint(0, 5) for _ in range(rng.randint(1, 6))]
        best = min(
            sum(t - x for t, x in zip(tgt, a))
            for tgt in itertools.product(range(0, 12), repeat=len(a))
            if len(set(tgt)) == len(a) and all(t >= x for t, x in zip(tgt, a))
        ) if len(a) <= 4 else None
        if best is not None:
            assert s.minIncrementForUnique(a) == best


def test_946():
    s = sol("946-validate-stack-sequences", "validate-stack-sequences")
    assert s.validateStackSequences([1, 2, 3, 4, 5], [4, 5, 3, 2, 1])
    assert not s.validateStackSequences([1, 2, 3, 4, 5], [4, 3, 5, 1, 2])
    for n in range(1, 6):
        pushed = list(range(n))
        for pop in itertools.permutations(pushed):
            st, j = [], 0
            for x in pushed:
                st.append(x)
                while st and st[-1] == pop[j]:
                    st.pop()
                    j += 1
                    if j == n:
                        break
            assert s.validateStackSequences(pushed, list(pop)) == (j == n)
