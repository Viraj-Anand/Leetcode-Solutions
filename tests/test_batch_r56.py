import random

from helpers import build_tree, load_solution, tree_to_list


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_maximum_binary_tree():
    s = _sol("654-maximum-binary-tree", "maximum-binary-tree")
    assert tree_to_list(s.constructMaximumBinaryTree([3, 2, 1, 6, 0, 5])) == [6, 3, 5, None, 2, 0, None, None, 1]
    assert tree_to_list(s.constructMaximumBinaryTree([3, 2, 1])) == [3, None, 2, None, 1]
    assert tree_to_list(s.constructMaximumBinaryTree([7])) == [7]
    assert s.constructMaximumBinaryTree([]) is None

    def ref(a):
        if not a:
            return None
        m = a.index(max(a))
        return (a[m], ref(a[:m]), ref(a[m + 1:]))

    def shape(n):
        return None if n is None else (n.val, shape(n.left), shape(n.right))

    rng = random.Random(1)
    for _ in range(100):
        a = rng.sample(range(50), rng.randint(1, 15))
        assert shape(s.constructMaximumBinaryTree(a)) == ref(a)
    # deep chain must not hit the recursion limit
    assert s.constructMaximumBinaryTree(list(range(1000, 0, -1))).val == 1000


def test_robot_return_to_origin():
    s = _sol("657-robot-return-to-origin", "robot-return-to-origin")
    assert s.judgeCircle("UD") is True
    assert s.judgeCircle("LL") is False
    assert s.judgeCircle("RLUD") is True
    assert s.judgeCircle("UDL") is False
    assert s.judgeCircle("UR" * 100 + "DL" * 100) is True


def test_find_k_closest_elements():
    s = _sol("658-find-k-closest-elements", "find-k-closest-elements")
    assert s.findClosestElements([1, 2, 3, 4, 5], 4, 3) == [1, 2, 3, 4]
    assert s.findClosestElements([1, 1, 2, 3, 4, 5], 4, -1) == [1, 1, 2, 3]
    assert s.findClosestElements([1, 2, 3, 4, 5], 4, 10) == [2, 3, 4, 5]
    assert s.findClosestElements([1], 1, 5) == [1]
    rng = random.Random(2)
    for _ in range(300):
        arr = sorted(rng.randint(-10, 10) for _ in range(rng.randint(1, 12)))
        k = rng.randint(1, len(arr))
        x = rng.randint(-15, 15)
        want = sorted(sorted(arr, key=lambda v: (abs(v - x), v))[:k])
        assert s.findClosestElements(arr, k, x) == want


def test_maximum_width_of_binary_tree():
    s = _sol("662-maximum-width-of-binary-tree", "maximum-width-of-binary-tree")
    w = s.widthOfBinaryTree
    assert w(build_tree([1, 3, 2, 5, 3, None, 9])) == 4
    assert w(build_tree([1, 3, 2, 5, None, None, 9, 6, None, 7])) == 7
    assert w(build_tree([1, 3, 2, 5])) == 2
    assert w(build_tree([1])) == 1
    assert w(None) == 0
    # skewed deep tree: widths stay 1 (and positions must not blow up)
    root = cur = build_tree([1])
    for _ in range(3000):
        cur.right = type(root)(1)
        cur = cur.right
    assert w(root) == 1


def test_longest_continuous_increasing_subsequence():
    s = _sol("674-longest-continuous-increasing-subsequence", "longest-continuous-increasing-subsequence")
    f = s.findLengthOfLCIS
    assert f([1, 3, 5, 4, 7]) == 3
    assert f([2, 2, 2, 2, 2]) == 1
    assert f([5]) == 1
    assert f([1, 2, 3, 4]) == 4
    assert f([4, 3, 2, 1]) == 1
    rng = random.Random(3)
    for _ in range(200):
        a = [rng.randint(0, 5) for _ in range(rng.randint(1, 12))]
        best = max(j - i + 1 for i in range(len(a)) for j in range(i, len(a))
                   if all(a[t] < a[t + 1] for t in range(i, j)))
        assert f(a) == best


def test_count_binary_substrings():
    s = _sol("696-count-binary-substrings", "count-binary-substrings")
    f = s.countBinarySubstrings
    assert f("00110011") == 6
    assert f("10101") == 4
    assert f("0") == 0
    assert f("0000") == 0
    assert f("0011") == 2
    rng = random.Random(4)
    for _ in range(200):
        t = "".join(rng.choice("01") for _ in range(rng.randint(1, 14)))
        cnt = 0
        for i in range(len(t)):
            for j in range(i + 2, len(t) + 1, 2):
                sub = t[i:j]
                h = len(sub) // 2
                if sub == sub[0] * h + (("1" if sub[0] == "0" else "0") * h):
                    cnt += 1
        assert f(t) == cnt
    assert f("01" * 50000) == 99999


def test_degree_of_an_array():
    s = _sol("697-degree-of-an-array", "degree-of-an-array")
    f = s.findShortestSubArray
    assert f([1, 2, 2, 3, 1]) == 2
    assert f([1, 2, 2, 3, 1, 4, 2]) == 6
    assert f([7]) == 1
    rng = random.Random(5)
    for _ in range(200):
        a = [rng.randint(0, 4) for _ in range(rng.randint(1, 12))]
        deg = max(a.count(v) for v in a)
        best = min(j - i + 1 for i in range(len(a)) for j in range(i, len(a))
                   if max(a[i:j + 1].count(v) for v in a[i:j + 1]) == deg)
        assert f(a) == best


def test_non_negative_integers_without_consecutive_ones():
    s = _sol("600-non-negative-integers-without-consecutive-ones", "non-negative-integers-without-consecutive-ones")
    f = s.findIntegers
    assert f(5) == 5
    assert f(1) == 2
    assert f(2) == 3
    for n in range(1, 600):
        assert f(n) == sum(1 for i in range(n + 1) if "11" not in bin(i))
    # all k-bit numbers: count is Fibonacci(k + 2)
    a, b = 1, 2
    for _ in range(29):
        a, b = b, a + b
    assert f(2 ** 30 - 1) == b
