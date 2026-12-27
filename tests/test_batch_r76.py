"""Tests for batch r76: 895, 896, 897, 898, 899, 901, 903, 904."""
import random
from itertools import permutations

from helpers import build_tree, load_solution, tree_to_list


def sol(folder, slug, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", class_name=class_name)


# ---------- 895 Maximum Frequency Stack ----------
def test_freq_stack_example():
    s = sol("895-maximum-frequency-stack", "maximum-frequency-stack", "FreqStack")
    for v in [5, 7, 5, 7, 4, 5]:
        s.push(v)
    assert [s.pop() for _ in range(4)] == [5, 7, 5, 4]


def test_freq_stack_random():
    rng = random.Random(1)
    for _ in range(100):
        s = sol("895-maximum-frequency-stack", "maximum-frequency-stack", "FreqStack")
        ref = []
        for _ in range(40):
            if ref and rng.random() < 0.4:
                best = max(ref.count(x) for x in ref)
                i = max(i for i, x in enumerate(ref) if ref.count(x) == best)
                assert s.pop() == ref.pop(i)
            else:
                v = rng.randint(0, 4)
                ref.append(v)
                s.push(v)


# ---------- 896 Monotonic Array ----------
def test_monotonic():
    f = sol("896-monotonic-array", "monotonic-array").isMonotonic
    assert f([1, 2, 2, 3])
    assert f([6, 5, 4, 4])
    assert not f([1, 3, 2])
    assert f([1])
    assert f([2, 2, 2])


# ---------- 897 Increasing Order Search Tree ----------
def test_increasing_bst():
    f = sol("897-increasing-order-search-tree", "increasing-order-search-tree").increasingBST
    out = f(build_tree([5, 3, 6, 2, 4, None, 8, 1, None, None, None, 7, 9]))
    assert tree_to_list(out) == [1, None, 2, None, 3, None, 4, None, 5, None, 6, None, 7, None, 8, None, 9]
    assert tree_to_list(f(build_tree([5, 1, 7]))) == [1, None, 5, None, 7]
    assert f(None) is None


# ---------- 898 Bitwise ORs of Subarrays ----------
def test_bitwise_ors():
    f = sol("898-bitwise-ors-of-subarrays", "bitwise-ors-of-subarrays").subarrayBitwiseORs
    assert f([0]) == 1
    assert f([1, 1, 2]) == 3
    assert f([1, 2, 4]) == 6
    rng = random.Random(2)
    for _ in range(100):
        a = [rng.randint(0, 20) for _ in range(rng.randint(1, 10))]
        brute = set()
        for i in range(len(a)):
            c = 0
            for j in range(i, len(a)):
                c |= a[j]
                brute.add(c)
        assert f(a) == len(brute)


# ---------- 899 Orderly Queue ----------
def test_orderly_queue():
    f = sol("899-orderly-queue", "orderly-queue").orderlyQueue
    assert f("cba", 1) == "acb"
    assert f("baaca", 3) == "aaabc"
    rng = random.Random(3)
    for _ in range(100):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 6)))
        k = rng.randint(1, 3)
        seen, stack = {s}, [s]
        while stack:
            t = stack.pop()
            for i in range(min(k, len(t))):
                u = t[:i] + t[i + 1:] + t[i]
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        assert f(s, k) == min(seen)


# ---------- 901 Online Stock Span ----------
def test_stock_spanner():
    s = sol("901-online-stock-span", "online-stock-span", "StockSpanner")
    assert [s.next(p) for p in [100, 80, 60, 70, 60, 75, 85]] == [1, 1, 1, 2, 1, 4, 6]


# ---------- 903 Valid Permutations for DI Sequence ----------
def test_di_sequence():
    f = sol("903-valid-permutations-for-di-sequence", "valid-permutations-for-di-sequence").numPermsDISequence
    assert f("DID") == 5
    assert f("D") == 1
    for s in ["I", "DD", "IDI", "DIDID", "IIDDI"]:
        n = len(s)
        cnt = sum(
            all((p[i] < p[i + 1]) == (c == "I") for i, c in enumerate(s))
            for p in permutations(range(n + 1))
        )
        assert f(s) == cnt
    assert isinstance(f("I" * 200), int)


# ---------- 904 Fruit Into Baskets ----------
def test_fruit_baskets():
    f = sol("904-fruit-into-baskets", "fruit-into-baskets").totalFruit
    assert f([1, 2, 1]) == 3
    assert f([0, 1, 2, 2]) == 3
    assert f([1, 2, 3, 2, 2]) == 4
    assert f([1]) == 1
