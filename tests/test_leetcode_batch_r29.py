"""Tests for 126, 140, 145, 147, 149, 151, 154 and 165."""

import random
from math import gcd

from helpers import build_list, build_tree, list_to_values, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_word_ladder_ii():
    s = _sol("126-word-ladder-ii", "word-ladder-ii")
    got = s.findLadders("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
    assert sorted(got) == [["hit", "hot", "dot", "dog", "cog"], ["hit", "hot", "lot", "log", "cog"]]
    assert s.findLadders("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == []
    assert s.findLadders("a", "c", ["a", "b", "c"]) == [["a", "c"]]
    assert s.findLadders("hot", "hot", ["hot"]) == [] or s.findLadders("hot", "hot", ["hot"]) == [["hot"]]


def test_word_break_ii():
    s = _sol("140-word-break-ii", "word-break-ii")
    assert sorted(s.wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"])) == [
        "cat sand dog", "cats and dog"]
    assert sorted(s.wordBreak("pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"])) == [
        "pine apple pen apple", "pine applepen apple", "pineapple pen apple"]
    assert s.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) == []
    assert s.wordBreak("aaaaaaaaaaaaaaaaaaaaaaaaaaab", ["a", "aa", "aaa"]) == []
    assert len(s.wordBreak("aaaa", ["a", "aa"])) == 5


def test_postorder_traversal():
    s = _sol("145-binary-tree-postorder-traversal", "binary-tree-postorder-traversal")
    assert s.postorderTraversal(build_tree([1, None, 2, 3])) == [3, 2, 1]
    assert s.postorderTraversal(None) == []
    assert s.postorderTraversal(build_tree([1])) == [1]
    assert s.postorderTraversal(build_tree([1, 2, 3, 4, 5, None, 6])) == [4, 5, 2, 6, 3, 1]


def test_insertion_sort_list():
    s = _sol("147-insertion-sort-list", "insertion-sort-list")
    assert list_to_values(s.insertionSortList(build_list([4, 2, 1, 3]))) == [1, 2, 3, 4]
    assert list_to_values(s.insertionSortList(build_list([-1, 5, 3, 4, 0]))) == [-1, 0, 3, 4, 5]
    assert s.insertionSortList(None) is None
    rng = random.Random(3)
    for _ in range(100):
        vals = [rng.randint(-5, 5) for _ in range(rng.randint(0, 15))]
        assert list_to_values(s.insertionSortList(build_list(vals))) == sorted(vals)


def _brute_max_points(pts):
    n = len(pts)
    best = min(n, 2)
    for i in range(n):
        for j in range(i + 1, n):
            c = sum((pts[j][0] - pts[i][0]) * (p[1] - pts[i][1]) == (pts[j][1] - pts[i][1]) * (p[0] - pts[i][0])
                    for p in pts)
            best = max(best, c)
    return best


def test_max_points():
    s = _sol("149-max-points-on-a-line", "max-points-on-a-line")
    assert s.maxPoints([[1, 1], [2, 2], [3, 3]]) == 3
    assert s.maxPoints([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]) == 4
    assert s.maxPoints([[0, 0]]) == 1
    assert s.maxPoints([[0, 0], [1, 5]]) == 2
    assert s.maxPoints([[0, 0], [0, 1], [0, 2], [1, 0]]) == 3  # vertical line
    assert s.maxPoints([[0, 0], [1, 0], [2, 0], [0, 1]]) == 3  # horizontal line
    assert s.maxPoints([[0, 0], [1, 1], [-1, -1], [2, 2]]) == 4  # negative direction
    rng = random.Random(5)
    for _ in range(150):
        pts = list({(rng.randint(-4, 4), rng.randint(-4, 4)) for _ in range(rng.randint(1, 10))})
        pts = [list(p) for p in pts]
        assert s.maxPoints(pts) == _brute_max_points(pts)
    assert gcd(0, 0) == 0


def test_reverse_words():
    s = _sol("151-reverse-words-in-a-string", "reverse-words-in-a-string")
    assert s.reverseWords("the sky is blue") == "blue is sky the"
    assert s.reverseWords("  hello world  ") == "world hello"
    assert s.reverseWords("a good   example") == "example good a"
    assert s.reverseWords("word") == "word"


def test_find_min_rotated_ii():
    s = _sol("154-find-minimum-in-rotated-sorted-array-ii", "find-minimum-in-rotated-sorted-array-ii")
    assert s.findMin([1, 3, 5]) == 1
    assert s.findMin([2, 2, 2, 0, 1]) == 0
    assert s.findMin([1]) == 1
    assert s.findMin([3, 1, 3]) == 1
    assert s.findMin([1, 1, 1, 1]) == 1
    assert s.findMin([10, 1, 10, 10, 10]) == 1
    rng = random.Random(7)
    for _ in range(300):
        base = sorted(rng.randint(0, 6) for _ in range(rng.randint(1, 12)))
        k = rng.randrange(len(base))
        assert s.findMin(base[k:] + base[:k]) == base[0]


def test_compare_version():
    s = _sol("165-compare-version-numbers", "compare-version-numbers")
    assert s.compareVersion("1.2", "1.10") == -1
    assert s.compareVersion("1.01", "1.001") == 0
    assert s.compareVersion("1.0", "1.0.0.0") == 0
    assert s.compareVersion("0.1", "1.1") == -1
    assert s.compareVersion("1.0.1", "1") == 1
    assert s.compareVersion("7.5.2.4", "7.5.3") == -1
