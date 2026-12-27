"""Tests for batch r78: 906, 917, 918, 919, 920, 921, 922, 923."""
import itertools
import random

from helpers import build_tree, load_solution, tree_to_list


def sol(folder, slug, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", class_name=class_name)


# ---------- 906 ----------
def _brute_super(lo, hi):
    c = 0
    r = 1
    while r * r <= hi:
        s = str(r)
        if s == s[::-1] and r * r >= lo:
            q = str(r * r)
            c += q == q[::-1]
        r += 1
    return c


def test_906_examples():
    s = sol("906-super-palindromes", "super-palindromes")
    assert s.superpalindromesInRange("4", "1000") == 4
    assert s.superpalindromesInRange("1", "2") == 1
    assert s.superpalindromesInRange("1", "999999999999999999") == 70


def test_906_random():
    s = sol("906-super-palindromes", "super-palindromes")
    rng = random.Random(1)
    for _ in range(30):
        lo = rng.randint(1, 10**6)
        hi = lo + rng.randint(0, 10**7)
        assert s.superpalindromesInRange(str(lo), str(hi)) == _brute_super(lo, hi)


# ---------- 917 ----------
def test_917_examples():
    s = sol("917-reverse-only-letters", "reverse-only-letters")
    assert s.reverseOnlyLetters("ab-cd") == "dc-ba"
    assert s.reverseOnlyLetters("a-bC-dEf-ghIj") == "j-Ih-gfE-dCba"
    assert s.reverseOnlyLetters("Test1ng-Leet=code-Q!") == "Qedo1ct-eeLg=ntse-T!"
    assert s.reverseOnlyLetters("7_28]") == "7_28]"


def test_917_random():
    s = sol("917-reverse-only-letters", "reverse-only-letters")
    rng = random.Random(2)
    for _ in range(300):
        t = "".join(rng.choice("abcXYZ-=!1") for _ in range(rng.randint(1, 15)))
        letters = [c for c in t if c.isalpha()][::-1]
        exp = "".join(letters.pop(0) if c.isalpha() else c for c in t)
        assert s.reverseOnlyLetters(t) == exp


# ---------- 918 ----------
def _brute_circ(a):
    n = len(a)
    best = None
    for i in range(n):
        tot = 0
        for l in range(n):
            tot += a[(i + l) % n]
            best = tot if best is None else max(best, tot)
    return best


def test_918_examples():
    s = sol("918-maximum-sum-circular-subarray", "maximum-sum-circular-subarray")
    assert s.maxSubarraySumCircular([1, -2, 3, -2]) == 3
    assert s.maxSubarraySumCircular([5, -3, 5]) == 10
    assert s.maxSubarraySumCircular([-3, -2, -3]) == -2
    assert s.maxSubarraySumCircular([-5]) == -5


def test_918_random():
    s = sol("918-maximum-sum-circular-subarray", "maximum-sum-circular-subarray")
    rng = random.Random(3)
    for _ in range(300):
        a = [rng.randint(-10, 10) for _ in range(rng.randint(1, 9))]
        assert s.maxSubarraySumCircular(a) == _brute_circ(a)


# ---------- 919 ----------
def test_919_example():
    c = load_solution("919-complete-binary-tree-inserter/complete-binary-tree-inserter.py",
                      build_tree([1, 2]), class_name="CBTInserter")
    assert c.insert(3) == 1
    assert c.insert(4) == 2
    assert tree_to_list(c.get_root()) == [1, 2, 3, 4]


def test_919_sequential_matches_heap_order():
    c = load_solution("919-complete-binary-tree-inserter/complete-binary-tree-inserter.py",
                      build_tree([0]), class_name="CBTInserter")
    for v in range(1, 40):
        # In a complete tree, node v (0-indexed) has parent (v - 1) // 2.
        assert c.insert(v) == (v - 1) // 2
    assert tree_to_list(c.get_root()) == list(range(40))


def test_919_from_incomplete_last_level():
    c = load_solution("919-complete-binary-tree-inserter/complete-binary-tree-inserter.py",
                      build_tree([1, 2, 3, 4, 5, 6]), class_name="CBTInserter")
    assert c.insert(7) == 3
    assert c.insert(8) == 4
    assert tree_to_list(c.get_root()) == [1, 2, 3, 4, 5, 6, 7, 8]


# ---------- 920 ----------
def _brute_playlists(n, goal, k):
    c = 0
    for p in itertools.product(range(n), repeat=goal):
        if len(set(p)) != n:
            continue
        if all(p[i] not in p[max(0, i - k):i] for i in range(goal)):
            c += 1
    return c


def test_920_examples():
    s = sol("920-number-of-music-playlists", "number-of-music-playlists")
    assert s.numMusicPlaylists(3, 3, 1) == 6
    assert s.numMusicPlaylists(2, 3, 0) == 6
    assert s.numMusicPlaylists(2, 3, 1) == 2
    assert s.numMusicPlaylists(16, 16, 4) == 789741546


def test_920_brute():
    s = sol("920-number-of-music-playlists", "number-of-music-playlists")
    for n in range(1, 5):
        for goal in range(n, 7):
            for k in range(n):
                assert s.numMusicPlaylists(n, goal, k) == _brute_playlists(n, goal, k), (n, goal, k)


# ---------- 921 ----------
def test_921_examples():
    s = sol("921-minimum-add-to-make-parentheses-valid", "minimum-add-to-make-parentheses-valid")
    assert s.minAddToMakeValid("())") == 1
    assert s.minAddToMakeValid("(((") == 3
    assert s.minAddToMakeValid("()") == 0
    assert s.minAddToMakeValid(")(") == 2


def _valid(t):
    d = 0
    for ch in t:
        d += 1 if ch == "(" else -1
        if d < 0:
            return False
    return d == 0


def test_921_random():
    s = sol("921-minimum-add-to-make-parentheses-valid", "minimum-add-to-make-parentheses-valid")
    rng = random.Random(4)
    for _ in range(100):
        t = "".join(rng.choice("()") for _ in range(rng.randint(1, 6)))
        # BFS over number of insertions.
        frontier = {t}
        moves = 0
        while not any(_valid(x) for x in frontier):
            frontier = {x[:i] + c + x[i:] for x in frontier for i in range(len(x) + 1) for c in "()"}
            moves += 1
        assert s.minAddToMakeValid(t) == moves


# ---------- 922 ----------
def test_922_examples():
    s = sol("922-sort-array-by-parity-ii", "sort-array-by-parity-ii")
    out = s.sortArrayByParityII([4, 2, 5, 7])
    assert sorted(out) == [2, 4, 5, 7] and all(v % 2 == i % 2 for i, v in enumerate(out))
    assert s.sortArrayByParityII([2, 3]) == [2, 3]


def test_922_random():
    s = sol("922-sort-array-by-parity-ii", "sort-array-by-parity-ii")
    rng = random.Random(5)
    for _ in range(200):
        h = rng.randint(1, 8)
        a = [rng.randrange(0, 1000, 2) for _ in range(h)] + [rng.randrange(1, 1000, 2) for _ in range(h)]
        rng.shuffle(a)
        out = s.sortArrayByParityII(list(a))
        assert sorted(out) == sorted(a)
        assert all(v % 2 == i % 2 for i, v in enumerate(out))


# ---------- 923 ----------
def test_923_examples():
    s = sol("923-3sum-with-multiplicity", "3sum-with-multiplicity")
    assert s.threeSumMulti([1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 8) == 20
    assert s.threeSumMulti([1, 1, 2, 2, 2, 2], 5) == 12
    assert s.threeSumMulti([2, 1, 3], 6) == 1
    assert s.threeSumMulti([0] * 3000, 0) == (3000 * 2999 * 2998 // 6) % (10**9 + 7)


def test_923_random():
    s = sol("923-3sum-with-multiplicity", "3sum-with-multiplicity")
    rng = random.Random(6)
    for _ in range(200):
        a = [rng.randint(0, 6) for _ in range(rng.randint(3, 14))]
        t = rng.randint(0, 18)
        exp = sum(1 for x, y, z in itertools.combinations(a, 3) if x + y + z == t)
        assert s.threeSumMulti(a, t) == exp
