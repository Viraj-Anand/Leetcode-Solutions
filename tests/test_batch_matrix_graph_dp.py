"""Tests for 73, 189, 202, 253, 416, 543, 621, 994."""

import random
from collections import Counter

from helpers import build_tree, load_solution


def test_set_zeroes():
    sol = load_solution("73-set-matrix-zeroes/set-matrix-zeroes.py")
    m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    sol.setZeroes(m)
    assert m == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    m = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    sol.setZeroes(m)
    assert m == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
    m = [[1]]
    sol.setZeroes(m)
    assert m == [[1]]
    m = [[1, 0]]
    sol.setZeroes(m)
    assert m == [[0, 0]]


def test_set_zeroes_random():
    sol = load_solution("73-set-matrix-zeroes/set-matrix-zeroes.py")
    rng = random.Random(73)
    for _ in range(300):
        r, c = rng.randint(1, 6), rng.randint(1, 6)
        g = [[rng.choice([0, 1, 2, 3, 4, 5, 6, 7]) for _ in range(c)] for _ in range(r)]
        rows = {i for i in range(r) for j in range(c) if g[i][j] == 0}
        cols = {j for i in range(r) for j in range(c) if g[i][j] == 0}
        want = [[0 if i in rows or j in cols else g[i][j] for j in range(c)] for i in range(r)]
        sol.setZeroes(g)
        assert g == want


def test_rotate_array():
    sol = load_solution("189-rotate-array/rotate-array.py")
    rng = random.Random(189)
    a = [1, 2, 3, 4, 5, 6, 7]
    sol.rotate(a, 3)
    assert a == [5, 6, 7, 1, 2, 3, 4]
    a = [-1, -100, 3, 99]
    sol.rotate(a, 2)
    assert a == [3, 99, -1, -100]
    for _ in range(300):
        n = rng.randint(1, 10)
        a = [rng.randint(-5, 5) for _ in range(n)]
        k = rng.randint(0, 25)
        want = a[:]
        for _ in range(k % n):
            want.insert(0, want.pop())
        sol.rotate(a, k)
        assert a == want


def test_is_happy():
    sol = load_solution("202-happy-number/happy-number.py")

    def ref(n):
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = sum(int(d) ** 2 for d in str(n))
        return n == 1

    assert sol.isHappy(19) is True
    assert sol.isHappy(2) is False
    assert sol.isHappy(1) is True
    for n in list(range(1, 1000)) + [2**31 - 1]:
        assert sol.isHappy(n) == ref(n), n


def test_min_meeting_rooms():
    sol = load_solution("253-meeting-rooms-ii/meeting-rooms-ii.py")
    assert sol.minMeetingRooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert sol.minMeetingRooms([[7, 10], [2, 4]]) == 1
    assert sol.minMeetingRooms([[1, 5], [5, 9]]) == 1  # touching ends share a room
    rng = random.Random(253)
    for _ in range(300):
        iv = []
        for _ in range(rng.randint(1, 8)):
            s = rng.randint(0, 15)
            iv.append([s, s + rng.randint(1, 6)])
        want = max(sum(1 for s, e in iv if s <= t < e) for t in range(0, 25))
        assert sol.minMeetingRooms(iv) == want


def test_can_partition():
    sol = load_solution("416-partition-equal-subset-sum/partition-equal-subset-sum.py")
    assert sol.canPartition([1, 5, 11, 5]) is True
    assert sol.canPartition([1, 2, 3, 5]) is False
    assert sol.canPartition([1]) is False
    assert sol.canPartition([100] * 200) is True
    rng = random.Random(416)
    for _ in range(300):
        nums = [rng.randint(1, 12) for _ in range(rng.randint(1, 9))]
        sums = {0}
        for x in nums:
            sums |= {s + x for s in sums}
        total = sum(nums)
        want = total % 2 == 0 and total // 2 in sums
        assert sol.canPartition(nums) == want


def test_diameter_of_binary_tree():
    sol = load_solution("543-diameter-of-binary-tree/diameter-of-binary-tree.py")
    assert sol.diameterOfBinaryTree(build_tree([1, 2, 3, 4, 5])) == 3
    assert sol.diameterOfBinaryTree(build_tree([1, 2])) == 1
    assert sol.diameterOfBinaryTree(build_tree([1])) == 0
    # longest path that avoids the root
    assert sol.diameterOfBinaryTree(build_tree([1, 2, None, 3, 4, 5, None, None, 6])) == 4


def test_diameter_deep_tree_no_recursion_error():
    sol = load_solution("543-diameter-of-binary-tree/diameter-of-binary-tree.py")
    import helpers
    root = helpers.build_tree([1])
    cur = root
    ns = {"TreeNode": type(root)}
    for _ in range(5000):
        cur.left = ns["TreeNode"](0)
        cur = cur.left
    assert sol.diameterOfBinaryTree(root) == 5000


def test_least_interval():
    sol = load_solution("621-task-scheduler/task-scheduler.py")
    assert sol.leastInterval(list("AAABBB"), 2) == 8
    assert sol.leastInterval(list("AAABBB"), 0) == 6
    assert sol.leastInterval(list("AAAAAABCDEFG"), 2) == 16
    assert sol.leastInterval(list("ACABDB"), 1) == 6

    def ref(tasks, n):
        # greedy simulation: always run the available task with the most remaining
        left = Counter(tasks)
        last = {}
        t = 0
        while any(left.values()):
            avail = [k for k, v in left.items() if v and t - last.get(k, -10**9) > n]
            if avail:
                k = max(avail, key=lambda k: left[k])
                left[k] -= 1
                last[k] = t
            t += 1
        return t

    rng = random.Random(621)
    for _ in range(300):
        tasks = [rng.choice("ABCD") for _ in range(rng.randint(1, 10))]
        n = rng.randint(0, 4)
        assert sol.leastInterval(tasks, n) == ref(tasks, n)


def test_oranges_rotting():
    sol = load_solution("994-rotting-oranges/rotting-oranges.py")
    assert sol.orangesRotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert sol.orangesRotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    assert sol.orangesRotting([[0, 2]]) == 0
    assert sol.orangesRotting([[0]]) == 0
    assert sol.orangesRotting([[1]]) == -1
    rng = random.Random(994)
    for _ in range(300):
        r, c = rng.randint(1, 5), rng.randint(1, 5)
        g = [[rng.choice([0, 1, 1, 2]) for _ in range(c)] for _ in range(r)]
        snap = [row[:] for row in g]
        # reference: repeated spreading until stable
        h = [row[:] for row in g]
        minutes = 0
        while True:
            nxt = [row[:] for row in h]
            changed = False
            for i in range(r):
                for j in range(c):
                    if h[i][j] == 1 and any(
                        0 <= i + a < r and 0 <= j + b < c and h[i + a][j + b] == 2
                        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))
                    ):
                        nxt[i][j] = 2
                        changed = True
            if not changed:
                break
            h = nxt
            minutes += 1
        want = -1 if any(1 in row for row in h) else minutes
        assert sol.orangesRotting(g) == want
