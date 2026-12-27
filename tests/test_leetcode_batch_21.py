"""Tests for 371, 409, 707, 784, 1235, 1448, 1480, 1768."""

import random
from collections import Counter
from itertools import product

from helpers import build_tree, load_solution


def _sol(folder, slug, *args, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=class_name)


def test_sum_of_two_integers():
    s = _sol("371-sum-of-two-integers", "sum-of-two-integers")
    assert s.getSum(1, 2) == 3
    assert s.getSum(2, 3) == 5
    assert s.getSum(-1, 1) == 0
    assert s.getSum(-2, -3) == -5
    assert s.getSum(0, 0) == 0
    rng = random.Random(1)
    for _ in range(300):
        a, b = rng.randint(-1000, 1000), rng.randint(-1000, 1000)
        assert s.getSum(a, b) == a + b
    assert s.getSum(2**30, 2**30 - 1) == 2**31 - 1
    assert s.getSum(-(2**31), 0) == -(2**31)


def test_longest_palindrome():
    s = _sol("409-longest-palindrome", "longest-palindrome")
    assert s.longestPalindrome("abccccdd") == 7
    assert s.longestPalindrome("a") == 1
    assert s.longestPalindrome("Aa") == 1
    assert s.longestPalindrome("aaaa") == 4
    assert s.longestPalindrome("aab") == 3
    rng = random.Random(2)
    for _ in range(100):
        t = "".join(rng.choice("abAB") for _ in range(rng.randint(1, 8)))
        pairs = sum(c // 2 * 2 for c in Counter(t).values())
        assert s.longestPalindrome(t) == pairs + (1 if pairs < len(t) else 0)


def test_design_linked_list():
    ll = _sol("707-design-linked-list", "design-linked-list", class_name="MyLinkedList")
    ll.addAtHead(1)
    ll.addAtTail(3)
    ll.addAtIndex(1, 2)
    assert ll.get(1) == 2
    ll.deleteAtIndex(1)
    assert ll.get(1) == 3
    assert ll.get(3) == -1
    assert ll.get(-1) == -1
    ll.addAtIndex(5, 9)  # beyond length: ignored
    assert ll.get(2) == -1
    ll.addAtIndex(2, 4)  # equals length: append
    assert ll.get(2) == 4
    ll.deleteAtIndex(10)  # invalid: ignored
    ll.deleteAtIndex(0)
    assert ll.get(0) == 3


def test_design_linked_list_random():
    rng = random.Random(3)
    for _ in range(30):
        ll = _sol("707-design-linked-list", "design-linked-list", class_name="MyLinkedList")
        ref = []
        for _ in range(60):
            op = rng.randint(0, 4)
            i, v = rng.randint(0, 8), rng.randint(0, 100)
            if op == 0:
                assert ll.get(i) == (ref[i] if i < len(ref) else -1)
            elif op == 1:
                ll.addAtHead(v)
                ref.insert(0, v)
            elif op == 2:
                ll.addAtTail(v)
                ref.append(v)
            elif op == 3:
                ll.addAtIndex(i, v)
                if i <= len(ref):
                    ref.insert(i, v)
            else:
                ll.deleteAtIndex(i)
                if i < len(ref):
                    ref.pop(i)
        assert [ll.get(i) for i in range(len(ref))] == ref
        assert ll.get(len(ref)) == -1


def test_letter_case_permutation():
    s = _sol("784-letter-case-permutation", "letter-case-permutation")
    assert sorted(s.letterCasePermutation("a1b2")) == sorted(["a1b2", "a1B2", "A1b2", "A1B2"])
    assert sorted(s.letterCasePermutation("3z4")) == ["3Z4", "3z4"]
    assert s.letterCasePermutation("123") == ["123"]
    rng = random.Random(4)
    for _ in range(50):
        t = "".join(rng.choice("aB1c9") for _ in range(rng.randint(1, 8)))
        expected = {"".join(p) for p in product(*[{c.lower(), c.upper()} for c in t])}
        got = s.letterCasePermutation(t)
        assert len(got) == len(set(got)) == len(expected)
        assert set(got) == expected


def _jobs_brute(start, end, profit):
    jobs = sorted(zip(start, end, profit))
    best = 0
    n = len(jobs)
    for mask in range(1 << n):
        chosen = [jobs[i] for i in range(n) if mask >> i & 1]
        if all(chosen[i][1] <= chosen[i + 1][0] for i in range(len(chosen) - 1)):
            best = max(best, sum(j[2] for j in chosen))
    return best


def test_job_scheduling():
    s = _sol("1235-maximum-profit-in-job-scheduling", "maximum-profit-in-job-scheduling")
    assert s.jobScheduling([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]) == 120
    assert s.jobScheduling([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]) == 150
    assert s.jobScheduling([1, 1, 1], [2, 3, 4], [5, 6, 4]) == 6
    assert s.jobScheduling([1], [2], [7]) == 7
    rng = random.Random(5)
    for _ in range(150):
        n = rng.randint(1, 8)
        st = [rng.randint(1, 10) for _ in range(n)]
        en = [x + rng.randint(1, 5) for x in st]
        pr = [rng.randint(1, 20) for _ in range(n)]
        assert s.jobScheduling(st, en, pr) == _jobs_brute(st, en, pr)


def test_good_nodes():
    s = _sol("1448-count-good-nodes-in-binary-tree", "count-good-nodes-in-binary-tree")
    assert s.goodNodes(build_tree([3, 1, 4, 3, None, 1, 5])) == 4
    assert s.goodNodes(build_tree([3, 3, None, 4, 2])) == 3
    assert s.goodNodes(build_tree([1])) == 1
    assert s.goodNodes(build_tree([-1, -2, -3])) == 1


def test_good_nodes_deep_chain():
    s = _sol("1448-count-good-nodes-in-binary-tree", "count-good-nodes-in-binary-tree")
    # degenerate right chain of 5000 increasing nodes: all good, must not hit recursion limit
    values = []
    for i in range(5000):
        values += [i, None]
    root = build_tree(values[:-1])
    assert s.goodNodes(root) == 5000


def test_running_sum():
    s = _sol("1480-running-sum-of-1d-array", "running-sum-of-1d-array")
    assert s.runningSum([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert s.runningSum([1, 1, 1, 1, 1]) == [1, 2, 3, 4, 5]
    assert s.runningSum([3, 1, 2, 10, 1]) == [3, 4, 6, 16, 17]
    assert s.runningSum([-5]) == [-5]


def test_merge_alternately():
    s = _sol("1768-merge-strings-alternately", "merge-strings-alternately")
    assert s.mergeAlternately("abc", "pqr") == "apbqcr"
    assert s.mergeAlternately("ab", "pqrs") == "apbqrs"
    assert s.mergeAlternately("abcd", "pq") == "apbqcd"
    assert s.mergeAlternately("a", "b") == "ab"
