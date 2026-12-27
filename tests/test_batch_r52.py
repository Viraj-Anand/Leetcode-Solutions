import itertools
import random
from collections import Counter

from helpers import TreeNode, build_tree, load_solution


def _sol(folder, slug, *args, **kw):
    return load_solution(f"{folder}/{slug}.py", *args, **kw)


def test_593_valid_square():
    s = _sol("593-valid-square", "valid-square")
    assert s.validSquare([0, 0], [1, 1], [1, 0], [0, 1]) is True
    assert s.validSquare([0, 0], [1, 1], [1, 0], [0, 12]) is False
    assert s.validSquare([1, 0], [-1, 0], [0, 1], [0, -1]) is True
    assert s.validSquare([0, 0], [0, 0], [0, 0], [0, 0]) is False
    rng = random.Random(593)
    for _ in range(300):
        pts = [[rng.randint(-3, 3), rng.randint(-3, 3)] for _ in range(4)]

        def brute(p):
            for perm in itertools.permutations(p):
                a, b, c, d = perm
                v = [(b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1]),
                     (d[0] - c[0], d[1] - c[1]), (a[0] - d[0], a[1] - d[1])]
                if v[0] == (0, 0):
                    continue
                if all(v[(i + 1) % 4] == (-v[i][1], v[i][0]) for i in range(4)):
                    return True
            return False
        assert s.validSquare(*pts) == brute(pts)


def test_594_longest_harmonious_subsequence():
    s = _sol("594-longest-harmonious-subsequence", "longest-harmonious-subsequence")
    assert s.findLHS([1, 3, 2, 2, 5, 2, 3, 7]) == 5
    assert s.findLHS([1, 2, 3, 4]) == 2
    assert s.findLHS([1, 1, 1, 1]) == 0
    rng = random.Random(594)
    for _ in range(200):
        a = [rng.randint(0, 5) for _ in range(rng.randint(1, 10))]
        best = 0
        for v in set(a):
            sub = [x for x in a if x in (v, v + 1)]
            if v + 1 in sub and v in sub:
                best = max(best, len(sub))
        assert s.findLHS(a) == best


def test_598_range_addition_ii():
    s = _sol("598-range-addition-ii", "range-addition-ii")
    assert s.maxCount(3, 3, [[2, 2], [3, 3]]) == 4
    assert s.maxCount(3, 3, []) == 9
    rng = random.Random(598)
    for _ in range(200):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        ops = [[rng.randint(1, m), rng.randint(1, n)] for _ in range(rng.randint(0, 5))]
        grid = [[0] * n for _ in range(m)]
        for a, b in ops:
            for i in range(a):
                for j in range(b):
                    grid[i][j] += 1
        mx = max(map(max, grid))
        assert s.maxCount(m, n, ops) == sum(row.count(mx) for row in grid)


def test_599_minimum_index_sum_of_two_lists():
    s = _sol("599-minimum-index-sum-of-two-lists", "minimum-index-sum-of-two-lists")
    assert s.findRestaurant(["Shogun", "Tapioca Express", "Burger King", "KFC"],
                            ["Piatti", "The Grill at Torrey Pines", "Hungry Hunter Steakhouse", "Shogun"]) == ["Shogun"]
    assert sorted(s.findRestaurant(["a", "b", "c"], ["c", "b", "a"])) == ["a", "b", "c"]
    assert s.findRestaurant(["a"], ["b"]) == []
    rng = random.Random(599)
    names = list("abcdefgh")
    for _ in range(200):
        l1 = rng.sample(names, rng.randint(1, 8))
        l2 = rng.sample(names, rng.randint(1, 8))
        sums = {x: l1.index(x) + l2.index(x) for x in l1 if x in l2}
        exp = sorted(x for x, v in sums.items() if v == min(sums.values())) if sums else []
        assert sorted(s.findRestaurant(l1, l2)) == exp


def _ref_tree2str(n):
    if not n:
        return ""
    if not n.left and not n.right:
        return str(n.val)
    r = str(n.val) + "(" + _ref_tree2str(n.left) + ")"
    if n.right:
        r += "(" + _ref_tree2str(n.right) + ")"
    return r


def test_606_construct_string_from_binary_tree():
    s = _sol("606-construct-string-from-binary-tree", "construct-string-from-binary-tree")
    assert s.tree2str(build_tree([1, 2, 3, 4])) == "1(2(4))(3)"
    assert s.tree2str(build_tree([1, 2, 3, None, 4])) == "1(2()(4))(3)"
    assert s.tree2str(build_tree([1])) == "1"
    rng = random.Random(606)

    def rand(d):
        if d == 0 or rng.random() < 0.3:
            return None
        n = TreeNode(rng.randint(-9, 9))
        n.left, n.right = rand(d - 1), rand(d - 1)
        return n
    for _ in range(200):
        t = rand(4) or TreeNode(0)
        assert s.tree2str(t) == _ref_tree2str(t)


def test_609_find_duplicate_file_in_system():
    s = _sol("609-find-duplicate-file-in-system", "find-duplicate-file-in-system")
    paths = ["root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)",
             "root/c/d 4.txt(efgh)", "root 4.txt(efgh)"]
    got = sorted(sorted(g) for g in s.findDuplicate(paths))
    assert got == [["root/a/1.txt", "root/c/3.txt"],
                   ["root/a/2.txt", "root/c/d/4.txt", "root/4.txt"]] or got == sorted([
        sorted(["root/a/1.txt", "root/c/3.txt"]),
        sorted(["root/a/2.txt", "root/c/d/4.txt", "root/4.txt"])])
    assert s.findDuplicate(["root/a 1.txt(x)"]) == []
    rng = random.Random(609)
    for _ in range(100):
        entries, exp = [], {}
        for d in range(rng.randint(1, 4)):
            files = []
            for f in range(rng.randint(1, 3)):
                c = rng.choice("xyz")
                files.append(f"f{f}.txt({c})")
                exp.setdefault(c, []).append(f"d{d}/f{f}.txt")
            entries.append(f"d{d} " + " ".join(files))
        want = sorted(sorted(v) for v in exp.values() if len(v) > 1)
        assert sorted(sorted(g) for g in s.findDuplicate(entries)) == want


def test_611_valid_triangle_number():
    s = _sol("611-valid-triangle-number", "valid-triangle-number")
    assert s.triangleNumber([2, 2, 3, 4]) == 3
    assert s.triangleNumber([4, 2, 3, 4]) == 4
    assert s.triangleNumber([0, 0, 0]) == 0
    assert s.triangleNumber([1]) == 0
    rng = random.Random(611)
    for _ in range(200):
        a = [rng.randint(0, 12) for _ in range(rng.randint(1, 9))]
        exp = sum(1 for x, y, z in itertools.combinations(a, 3)
                  if x + y > z and x + z > y and y + z > x)
        assert s.triangleNumber(list(a)) == exp


def test_622_design_circular_queue():
    q = _sol("622-design-circular-queue", "design-circular-queue", 3, class_name="MyCircularQueue")
    assert q.enQueue(1) and q.enQueue(2) and q.enQueue(3)
    assert q.enQueue(4) is False
    assert q.Rear() == 3 and q.isFull() is True
    assert q.deQueue() is True and q.enQueue(4) is True
    assert q.Rear() == 4 and q.Front() == 2
    e = _sol("622-design-circular-queue", "design-circular-queue", 1, class_name="MyCircularQueue")
    assert e.Front() == -1 and e.Rear() == -1 and e.isEmpty() and e.deQueue() is False
    rng = random.Random(622)
    for _ in range(50):
        k = rng.randint(1, 5)
        q = _sol("622-design-circular-queue", "design-circular-queue", k, class_name="MyCircularQueue")
        ref = []
        for _ in range(100):
            op = rng.choice("edfri")
            if op == "e":
                v = rng.randint(0, 99)
                ok = len(ref) < k
                if ok:
                    ref.append(v)
                assert q.enQueue(v) == ok
            elif op == "d":
                ok = bool(ref)
                if ok:
                    ref.pop(0)
                assert q.deQueue() == ok
            elif op == "f":
                assert q.Front() == (ref[0] if ref else -1)
            elif op == "r":
                assert q.Rear() == (ref[-1] if ref else -1)
            else:
                assert q.isEmpty() == (not ref) and q.isFull() == (len(ref) == k)
