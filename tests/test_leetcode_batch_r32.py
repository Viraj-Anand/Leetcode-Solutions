import random
from collections import Counter, deque

from helpers import build_tree, load_solution


def test_contains_duplicate_ii():
    f = load_solution("219-contains-duplicate-ii/contains-duplicate-ii.py").containsNearbyDuplicate
    assert f([1, 2, 3, 1], 3) is True
    assert f([1, 0, 1, 1], 1) is True
    assert f([1, 2, 3, 1, 2, 3], 2) is False
    assert f([1, 1], 0) is False
    rng = random.Random(219)
    for _ in range(300):
        nums = [rng.randint(-4, 4) for _ in range(rng.randint(1, 12))]
        k = rng.randint(0, 8)
        expected = any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i + 1, min(len(nums), i + k + 1)))
        assert f(nums, k) == expected


def test_contains_duplicate_iii():
    f = load_solution("220-contains-duplicate-iii/contains-duplicate-iii.py").containsNearbyAlmostDuplicate
    assert f([1, 2, 3, 1], 3, 0) is True
    assert f([1, 5, 9, 1, 5, 9], 2, 3) is False
    assert f([-3, 3], 2, 4) is False
    assert f([-1, 0], 1, 1) is True
    rng = random.Random(220)
    for _ in range(500):
        nums = [rng.randint(-15, 15) for _ in range(rng.randint(2, 12))]
        k = rng.randint(1, len(nums))
        t = rng.randint(0, 6)
        expected = any(abs(nums[i] - nums[j]) <= t for i in range(len(nums)) for j in range(i + 1, min(len(nums), i + k + 1)))
        assert f(nums, k, t) == expected


def test_count_complete_tree_nodes():
    f = load_solution("222-count-complete-tree-nodes/count-complete-tree-nodes.py").countNodes
    assert f(None) == 0
    assert f(build_tree([1])) == 1
    assert f(build_tree([1, 2, 3, 4, 5, 6])) == 6
    for n in range(0, 70):
        assert f(build_tree(list(range(1, n + 1)))) == n


def test_rectangle_area():
    f = load_solution("223-rectangle-area/rectangle-area.py").computeArea
    assert f(-3, 0, 3, 4, 0, -1, 9, 2) == 45
    assert f(-2, -2, 2, 2, -2, -2, 2, 2) == 16
    assert f(0, 0, 1, 1, 2, 2, 3, 3) == 2  # disjoint
    assert f(0, 0, 2, 2, 2, 0, 4, 2) == 8  # touching edge
    rng = random.Random(223)
    for _ in range(300):
        def rect():
            x1, x2 = sorted(rng.randint(-6, 6) for _ in range(2))
            y1, y2 = sorted(rng.randint(-6, 6) for _ in range(2))
            return x1, y1, x2, y2
        a, b = rect(), rect()
        cells = set()
        for r in (a, b):
            cells |= {(x, y) for x in range(r[0], r[2]) for y in range(r[1], r[3])}
        assert f(*a, *b) == len(cells)


def test_basic_calculator():
    f = load_solution("224-basic-calculator/basic-calculator.py").calculate
    assert f("1 + 1") == 2
    assert f(" 2-1 + 2 ") == 3
    assert f("(1+(4+5+2)-3)+(6+8)") == 23
    assert f("-(2+3)") == -5
    assert f("- (3 + (4 + 5))") == -12
    assert f("2-(5-6)") == 3
    assert f("12345") == 12345
    rng = random.Random(224)

    def gen(depth):
        parts = [str(rng.randint(0, 30)) if rng.random() < 0.6 or depth == 0 else "(" + gen(depth - 1) + ")"]
        for _ in range(rng.randint(0, 3)):
            term = str(rng.randint(0, 30)) if rng.random() < 0.6 or depth == 0 else "(" + gen(depth - 1) + ")"
            parts.append(rng.choice("+-") + term)
        expr = "".join(parts)
        return "-(" + expr + ")" if rng.random() < 0.2 else expr

    for _ in range(300):
        s = gen(3)
        assert f(s) == eval(s), s


def test_implement_stack_using_queues():
    def cls():
        return load_solution("225-implement-stack-using-queues/implement-stack-using-queues.py", class_name="MyStack")

    st = cls()
    assert st.empty() is True
    st.push(1)
    st.push(2)
    assert st.top() == 2
    assert st.pop() == 2
    assert st.empty() is False
    assert st.top() == 1
    assert st.pop() == 1
    assert st.empty() is True
    rng = random.Random(225)
    st, ref = cls(), []
    for _ in range(500):
        op = rng.choice("pppot")
        if op == "p":
            x = rng.randint(1, 9)
            st.push(x)
            ref.append(x)
        elif ref and op == "o":
            assert st.pop() == ref.pop()
        elif ref:
            assert st.top() == ref[-1]
        assert st.empty() == (not ref)


def test_summary_ranges():
    f = load_solution("228-summary-ranges/summary-ranges.py").summaryRanges
    assert f([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"]
    assert f([0, 2, 3, 4, 6, 8, 9]) == ["0", "2->4", "6", "8->9"]
    assert f([]) == []
    assert f([-1]) == ["-1"]
    assert f([-2147483648, 2147483647]) == ["-2147483648", "2147483647"]
    rng = random.Random(228)
    for _ in range(200):
        nums = sorted(rng.sample(range(-10, 15), rng.randint(0, 15)))
        expected, covered = f(nums), []
        for r in expected:
            lo, _, hi = r.partition("->")
            covered.extend(range(int(lo), int(hi or lo) + 1))
        assert covered == nums
        assert len(expected) == sum(1 for i, x in enumerate(nums) if i == 0 or nums[i - 1] != x - 1)


def test_majority_element_ii():
    f = load_solution("229-majority-element-ii/majority-element-ii.py").majorityElement
    assert f([3, 2, 3]) == [3]
    assert f([1]) == [1]
    assert sorted(f([1, 2])) == [1, 2]
    assert f([1, 1, 1, 3, 3, 2, 2, 2]) in ([1, 2], [2, 1])
    rng = random.Random(229)
    for _ in range(500):
        nums = [rng.randint(0, 4) for _ in range(rng.randint(1, 15))]
        expected = sorted(v for v, c in Counter(nums).items() if c > len(nums) // 3)
        assert sorted(f(nums)) == expected
