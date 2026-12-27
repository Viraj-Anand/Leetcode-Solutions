import itertools
import random
from math import isqrt

from helpers import build_tree, load_solution, tree_to_list


def _sol(folder, slug, *args, **kw):
    return load_solution(f"{folder}/{slug}.py", *args, **kw)


def test_623_add_one_row_to_tree():
    s = _sol("623-add-one-row-to-tree", "add-one-row-to-tree")
    assert tree_to_list(s.addOneRow(build_tree([4, 2, 6, 3, 1, 5]), 1, 2)) == [4, 1, 1, 2, None, None, 6, 3, 1, 5]
    assert tree_to_list(s.addOneRow(build_tree([4, 2, None, 3, 1]), 1, 3)) == [4, 2, None, 1, 1, 3, None, None, 1]
    assert tree_to_list(s.addOneRow(build_tree([1, 2]), 5, 1)) == [5, 1, None, 2]
    # depth one past the deepest level: new leaves
    assert tree_to_list(s.addOneRow(build_tree([1]), 7, 2)) == [1, 7, 7]


def test_628_maximum_product_of_three_numbers():
    s = _sol("628-maximum-product-of-three-numbers", "maximum-product-of-three-numbers")
    assert s.maximumProduct([1, 2, 3]) == 6
    assert s.maximumProduct([1, 2, 3, 4]) == 24
    assert s.maximumProduct([-1, -2, -3]) == -6
    assert s.maximumProduct([-100, -98, -1, 2, 3, 4]) == 39200
    rng = random.Random(628)
    for _ in range(300):
        nums = [rng.randint(-8, 8) for _ in range(rng.randint(3, 8))]
        assert s.maximumProduct(nums) == max(a * b * c for a, b, c in itertools.combinations(nums, 3))


def test_629_k_inverse_pairs_array():
    s = _sol("629-k-inverse-pairs-array", "k-inverse-pairs-array")
    assert s.kInversePairs(3, 0) == 1
    assert s.kInversePairs(3, 1) == 2
    assert s.kInversePairs(1, 0) == 1
    assert s.kInversePairs(1, 5) == 0
    for n in range(1, 7):
        for k in range(0, 17):
            brute = sum(
                1 for p in itertools.permutations(range(n))
                if sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n)) == k
            )
            assert s.kInversePairs(n, k) == brute
    assert 0 <= s.kInversePairs(1000, 1000) < 10**9 + 7


def test_630_course_schedule_iii():
    s = _sol("630-course-schedule-iii", "course-schedule-iii")
    assert s.scheduleCourse([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]) == 3
    assert s.scheduleCourse([[1, 2]]) == 1
    assert s.scheduleCourse([[3, 2], [4, 3]]) == 0
    rng = random.Random(630)
    for _ in range(300):
        courses = [[rng.randint(1, 6), rng.randint(1, 15)] for _ in range(rng.randint(1, 7))]
        best = 0
        for r in range(len(courses) + 1):
            for sub in itertools.combinations(courses, r):
                t, ok = 0, True
                for d, last in sorted(sub, key=lambda c: c[1]):
                    t += d
                    if t > last:
                        ok = False
                        break
                if ok:
                    best = max(best, r)
        assert s.scheduleCourse(courses) == best


def test_633_sum_of_square_numbers():
    s = _sol("633-sum-of-square-numbers", "sum-of-square-numbers")
    assert s.judgeSquareSum(5) is True
    assert s.judgeSquareSum(3) is False
    assert s.judgeSquareSum(0) is True
    assert s.judgeSquareSum(1) is True
    assert s.judgeSquareSum(2**31 - 1) is False
    for c in range(0, 300):
        brute = any(isqrt(c - a * a) ** 2 == c - a * a for a in range(isqrt(c) + 1))
        assert s.judgeSquareSum(c) is brute


def test_636_exclusive_time_of_functions():
    s = _sol("636-exclusive-time-of-functions", "exclusive-time-of-functions")
    assert s.exclusiveTime(2, ["0:start:0", "1:start:2", "1:end:5", "0:end:6"]) == [3, 4]
    assert s.exclusiveTime(1, ["0:start:0", "0:start:2", "0:end:5", "0:start:6", "0:end:6", "0:end:7"]) == [8]
    assert s.exclusiveTime(2, ["0:start:0", "0:start:2", "0:end:5", "1:start:6", "1:end:6", "0:end:7"]) == [7, 1]
    assert s.exclusiveTime(1, ["0:start:0", "0:end:0"]) == [1]


def test_640_solve_the_equation():
    s = _sol("640-solve-the-equation", "solve-the-equation")
    assert s.solveEquation("x+5-3+x=6+x-2") == "x=2"
    assert s.solveEquation("x=x") == "Infinite solutions"
    assert s.solveEquation("2x=x") == "x=0"
    assert s.solveEquation("x=x+2") == "No solution"
    assert s.solveEquation("-x=1") == "x=-1"
    assert s.solveEquation("0x=0") == "Infinite solutions"
    assert s.solveEquation("2x+3x-6x=x+2") == "x=-1"
    assert s.solveEquation("1+x=0x+3") == "x=2"


def test_650_2_keys_keyboard():
    s = _sol("650-2-keys-keyboard", "2-keys-keyboard")
    assert s.minSteps(1) == 0
    assert s.minSteps(3) == 3
    assert s.minSteps(9) == 6
    assert s.minSteps(1000) == 21
    # BFS over (screen, clipboard) states
    from collections import deque
    for n in range(1, 40):
        seen = {(1, 0)}
        q = deque([(1, 0, 0)])
        ans = None
        while q:
            a, c, d = q.popleft()
            if a == n:
                ans = d
                break
            for st in ((a, a), (a + c, c)):
                if st[0] <= n and st[1] <= n and c >= 0 and st not in seen and (st != (a + c, c) or c):
                    seen.add(st)
                    q.append((st[0], st[1], d + 1))
        assert s.minSteps(n) == ans
