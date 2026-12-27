"""Tests for problems 58, 59, 60, 71, 80, 82, 86 and 88."""
import itertools
import random

from helpers import build_list, list_to_values, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_length_of_last_word():
    s = _sol("58-length-of-last-word", "length-of-last-word")
    assert s.lengthOfLastWord("Hello World") == 5
    assert s.lengthOfLastWord("   fly me   to   the moon  ") == 4
    assert s.lengthOfLastWord("luffy is still joyboy") == 6
    assert s.lengthOfLastWord("a") == 1
    assert s.lengthOfLastWord("a   ") == 1


def test_length_of_last_word_random():
    s = _sol("58-length-of-last-word", "length-of-last-word")
    rng = random.Random(58)
    for _ in range(300):
        text = "".join(rng.choice("ab  ") for _ in range(rng.randint(1, 12)))
        if not text.split():
            continue
        assert s.lengthOfLastWord(text) == len(text.split()[-1])


def test_spiral_matrix_ii():
    s = _sol("59-spiral-matrix-ii", "spiral-matrix-ii")
    assert s.generateMatrix(1) == [[1]]
    assert s.generateMatrix(2) == [[1, 2], [4, 3]]
    assert s.generateMatrix(3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
    g = s.generateMatrix(4)
    assert g == [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]


def test_spiral_matrix_ii_properties():
    s = _sol("59-spiral-matrix-ii", "spiral-matrix-ii")
    for n in range(1, 21):
        g = s.generateMatrix(n)
        assert sorted(v for row in g for v in row) == list(range(1, n * n + 1))
        # consecutive values must be adjacent cells
        pos = {v: (r, c) for r, row in enumerate(g) for c, v in enumerate(row)}
        for v in range(1, n * n):
            (r1, c1), (r2, c2) = pos[v], pos[v + 1]
            assert abs(r1 - r2) + abs(c1 - c2) == 1


def test_permutation_sequence():
    s = _sol("60-permutation-sequence", "permutation-sequence")
    assert s.getPermutation(3, 3) == "213"
    assert s.getPermutation(4, 9) == "2314"
    assert s.getPermutation(3, 1) == "123"
    assert s.getPermutation(1, 1) == "1"


def test_permutation_sequence_exhaustive():
    s = _sol("60-permutation-sequence", "permutation-sequence")
    for n in range(1, 7):
        perms = ["".join(p) for p in itertools.permutations("123456789"[:n])]
        for k, expected in enumerate(perms, 1):
            assert s.getPermutation(n, k) == expected
    assert s.getPermutation(9, 362880) == "987654321"


def test_simplify_path():
    s = _sol("71-simplify-path", "simplify-path")
    assert s.simplifyPath("/home/") == "/home"
    assert s.simplifyPath("/home//foo/") == "/home/foo"
    assert s.simplifyPath("/home/user/Documents/../Pictures") == "/home/user/Pictures"
    assert s.simplifyPath("/../") == "/"
    assert s.simplifyPath("/.../a/../b/c/../d/./") == "/.../b/d"
    assert s.simplifyPath("/") == "/"
    assert s.simplifyPath("/a/./b/../../c/") == "/c"


def test_simplify_path_random():
    import posixpath

    s = _sol("71-simplify-path", "simplify-path")
    rng = random.Random(71)
    for _ in range(300):
        parts = [rng.choice(["a", "b", ".", "..", "", "..."]) for _ in range(rng.randint(0, 8))]
        path = "/" + "/".join(parts)
        expected = posixpath.normpath(path)
        if expected.startswith("//"):
            expected = expected[1:]
        assert s.simplifyPath(path) == expected


def _dedupe_ref(nums):
    out = []
    for x in nums:
        if out.count(x) < 2:
            out.append(x)
    return out


def test_remove_duplicates_ii_examples():
    s = _sol("80-remove-duplicates-from-sorted-array-ii", "remove-duplicates-from-sorted-array-ii")
    a = [1, 1, 1, 2, 2, 3]
    k = s.removeDuplicates(a)
    assert k == 5 and a[:k] == [1, 1, 2, 2, 3]
    a = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k = s.removeDuplicates(a)
    assert k == 7 and a[:k] == [0, 0, 1, 1, 2, 3, 3]
    a = [1]
    assert s.removeDuplicates(a) == 1


def test_remove_duplicates_ii_random():
    s = _sol("80-remove-duplicates-from-sorted-array-ii", "remove-duplicates-from-sorted-array-ii")
    rng = random.Random(80)
    for _ in range(300):
        nums = sorted(rng.randint(-3, 3) for _ in range(rng.randint(1, 15)))
        expected = _dedupe_ref(nums)
        k = s.removeDuplicates(nums)
        assert k == len(expected)
        assert nums[:k] == expected


def test_remove_duplicates_list_ii():
    s = _sol("82-remove-duplicates-from-sorted-list-ii", "remove-duplicates-from-sorted-list-ii")
    assert list_to_values(s.deleteDuplicates(build_list([1, 2, 3, 3, 4, 4, 5]))) == [1, 2, 5]
    assert list_to_values(s.deleteDuplicates(build_list([1, 1, 1, 2, 3]))) == [2, 3]
    assert list_to_values(s.deleteDuplicates(build_list([]))) == []
    assert list_to_values(s.deleteDuplicates(build_list([1, 1]))) == []
    assert list_to_values(s.deleteDuplicates(build_list([1, 2, 2]))) == [1]


def test_remove_duplicates_list_ii_random():
    s = _sol("82-remove-duplicates-from-sorted-list-ii", "remove-duplicates-from-sorted-list-ii")
    rng = random.Random(82)
    for _ in range(300):
        vals = sorted(rng.randint(-4, 4) for _ in range(rng.randint(0, 14)))
        expected = [v for v in vals if vals.count(v) == 1]
        assert list_to_values(s.deleteDuplicates(build_list(vals))) == expected


def test_partition_list():
    s = _sol("86-partition-list", "partition-list")
    assert list_to_values(s.partition(build_list([1, 4, 3, 2, 5, 2]), 3)) == [1, 2, 2, 4, 3, 5]
    assert list_to_values(s.partition(build_list([2, 1]), 2)) == [1, 2]
    assert list_to_values(s.partition(build_list([]), 1)) == []


def test_partition_list_random():
    s = _sol("86-partition-list", "partition-list")
    rng = random.Random(86)
    for _ in range(300):
        vals = [rng.randint(-5, 5) for _ in range(rng.randint(0, 15))]
        x = rng.randint(-6, 6)
        expected = [v for v in vals if v < x] + [v for v in vals if v >= x]
        assert list_to_values(s.partition(build_list(vals), x)) == expected


def test_merge_sorted_array():
    s = _sol("88-merge-sorted-array", "merge-sorted-array")
    a = [1, 2, 3, 0, 0, 0]
    s.merge(a, 3, [2, 5, 6], 3)
    assert a == [1, 2, 2, 3, 5, 6]
    a = [1]
    s.merge(a, 1, [], 0)
    assert a == [1]
    a = [0]
    s.merge(a, 0, [1], 1)
    assert a == [1]


def test_merge_sorted_array_random():
    s = _sol("88-merge-sorted-array", "merge-sorted-array")
    rng = random.Random(88)
    for _ in range(300):
        m, n = rng.randint(0, 10), rng.randint(0, 10)
        if m + n == 0:
            continue
        x = sorted(rng.randint(-9, 9) for _ in range(m))
        y = sorted(rng.randint(-9, 9) for _ in range(n))
        a = x + [0] * n
        s.merge(a, m, y, n)
        assert a == sorted(x + y)
