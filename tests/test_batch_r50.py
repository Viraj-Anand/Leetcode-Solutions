import itertools
import random

from helpers import load_solution


def _sol(folder, slug, **kw):
    return load_solution(f"{folder}/{slug}.py", **kw)


class NNode:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children


def test_547_number_of_provinces():
    s = _sol("547-number-of-provinces", "number-of-provinces")
    assert s.findCircleNum([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
    assert s.findCircleNum([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3
    rng = random.Random(547)
    for _ in range(100):
        n = rng.randint(1, 8)
        m = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.2:
                    m[i][j] = m[j][i] = 1
        seen, count = set(), 0
        for i in range(n):
            if i in seen:
                continue
            count += 1
            stack = [i]
            while stack:
                u = stack.pop()
                if u in seen:
                    continue
                seen.add(u)
                stack.extend(v for v in range(n) if m[u][v])
        assert s.findCircleNum(m) == count


def test_551_student_attendance_record_i():
    s = _sol("551-student-attendance-record-i", "student-attendance-record-i")
    assert s.checkRecord("PPALLP") is True
    assert s.checkRecord("PPALLL") is False
    assert s.checkRecord("AA") is False


def _eligible(r):
    return r.count("A") < 2 and "LLL" not in r


def test_552_student_attendance_record_ii():
    s = _sol("552-student-attendance-record-ii", "student-attendance-record-ii")
    assert s.checkRecord(1) == 3
    assert s.checkRecord(2) == 8
    assert s.checkRecord(10101) == 183236316
    for n in range(1, 9):
        brute = sum(_eligible("".join(r)) for r in itertools.product("APL", repeat=n))
        assert s.checkRecord(n) == brute


def test_553_optimal_division():
    s = _sol("553-optimal-division", "optimal-division")
    assert s.optimalDivision([1000, 100, 10, 2]) == "1000/(100/10/2)"
    assert s.optimalDivision([2, 3, 4]) == "2/(3/4)"
    assert s.optimalDivision([2]) == "2"
    assert s.optimalDivision([5, 7]) == "5/7"


def test_554_brick_wall():
    s = _sol("554-brick-wall", "brick-wall")
    assert s.leastBricks([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]) == 2
    assert s.leastBricks([[1], [1], [1]]) == 3
    rng = random.Random(554)
    for _ in range(100):
        width = rng.randint(1, 10)
        wall = []
        for _ in range(rng.randint(1, 6)):
            cuts = sorted(rng.sample(range(1, width), rng.randint(0, width - 1))) if width > 1 else []
            pts = [0] + cuts + [width]
            wall.append([b - a for a, b in zip(pts, pts[1:])])
        best = len(wall)
        for x in range(1, width):
            crossed = 0
            for row in wall:
                pos = 0
                for b in row:
                    if pos < x < pos + b:
                        crossed += 1
                    pos += b
            best = min(best, crossed)
        assert s.leastBricks(wall) == best


def test_556_next_greater_element_iii():
    s = _sol("556-next-greater-element-iii", "next-greater-element-iii")
    assert s.nextGreaterElement(12) == 21
    assert s.nextGreaterElement(21) == -1
    assert s.nextGreaterElement(2147483476) == 2147483647
    assert s.nextGreaterElement(2147483647) == -1
    assert s.nextGreaterElement(1999999999) == -1
    rng = random.Random(556)
    for _ in range(200):
        n = rng.randint(1, 99999)
        cands = {int("".join(p)) for p in itertools.permutations(str(n))}
        bigger = [c for c in cands if c > n]
        assert s.nextGreaterElement(n) == (min(bigger) if bigger else -1)


def test_557_reverse_words_in_a_string_iii():
    s = _sol("557-reverse-words-in-a-string-iii", "reverse-words-in-a-string-iii")
    assert s.reverseWords("Let's take LeetCode contest") == "s'teL ekat edoCteeL tsetnoc"
    assert s.reverseWords("Mr Ding") == "rM gniD"
    assert s.reverseWords("a") == "a"


def test_559_maximum_depth_of_n_ary_tree():
    s = _sol("559-maximum-depth-of-n-ary-tree", "maximum-depth-of-n-ary-tree")
    assert s.maxDepth(None) == 0
    assert s.maxDepth(NNode(1)) == 1
    root = NNode(1, [NNode(3, [NNode(5), NNode(6)]), NNode(2), NNode(4)])
    assert s.maxDepth(root) == 3
    deep = NNode(0)
    cur = deep
    for i in range(1, 1500):
        nxt = NNode(i, [])
        cur.children = [nxt]
        cur = nxt
    assert s.maxDepth(deep) == 1500
