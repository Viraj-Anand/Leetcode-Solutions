import random
from fractions import Fraction

from helpers import build_tree, tree_to_list, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_pascals_triangle_ii():
    s = _sol("119-pascals-triangle-ii", "pascals-triangle-ii")
    assert s.getRow(0) == [1]
    assert s.getRow(1) == [1, 1]
    assert s.getRow(3) == [1, 3, 3, 1]
    row = s.getRow(33)
    assert len(row) == 34 and row[0] == row[-1] == 1
    assert row[16] == 1166803110
    assert sum(row) == 2 ** 33


def test_reverse_string():
    s = _sol("344-reverse-string", "reverse-string")
    for text in ["hello", "Hannah", "a", "ab", "abc", ""]:
        arr = list(text)
        assert s.reverseString(arr) is None
        assert arr == list(text)[::-1]


def test_island_perimeter():
    s = _sol("463-island-perimeter", "island-perimeter")
    assert s.islandPerimeter([[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]) == 16
    assert s.islandPerimeter([[1]]) == 4
    assert s.islandPerimeter([[1, 0]]) == 4
    assert s.islandPerimeter([[1, 1, 1]]) == 8
    assert s.islandPerimeter([[1, 1], [1, 1]]) == 8


def test_fibonacci_number():
    s = _sol("509-fibonacci-number", "fibonacci-number")
    assert [s.fib(i) for i in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert s.fib(30) == 832040


def test_merge_two_binary_trees():
    s = _sol("617-merge-two-binary-trees", "merge-two-binary-trees")
    r = s.mergeTrees(build_tree([1, 3, 2, 5]), build_tree([2, 1, 3, None, 4, None, 7]))
    assert tree_to_list(r) == [3, 4, 5, 5, 4, None, 7]
    assert tree_to_list(s.mergeTrees(build_tree([1]), build_tree([1, 2]))) == [2, 2]
    assert tree_to_list(s.mergeTrees(build_tree([]), build_tree([1, 2]))) == [1, 2]
    assert tree_to_list(s.mergeTrees(build_tree([1, 2]), build_tree([]))) == [1, 2]
    assert s.mergeTrees(None, None) is None


def test_search_bst():
    s = _sol("700-search-in-a-binary-search-tree", "search-in-a-binary-search-tree")
    root = build_tree([4, 2, 7, 1, 3])
    assert tree_to_list(s.searchBST(root, 2)) == [2, 1, 3]
    assert s.searchBST(root, 5) is None
    assert s.searchBST(root, 4) is root
    assert s.searchBST(None, 1) is None


def test_keys_and_rooms():
    s = _sol("841-keys-and-rooms", "keys-and-rooms")
    assert s.canVisitAllRooms([[1], [2], [3], []]) is True
    assert s.canVisitAllRooms([[1, 3], [3, 0, 1], [2], [0]]) is False
    assert s.canVisitAllRooms([[], []]) is False
    assert s.canVisitAllRooms([[1], [0]]) is True


def _car_fleet_ref(target, position, speed):
    cars = sorted(zip(position, speed))
    times = [Fraction(target - p, v) for p, v in cars]
    count, slowest = 0, Fraction(0)
    for t in reversed(times):
        if t > slowest:
            count += 1
            slowest = t
    return count


def test_car_fleet():
    s = _sol("853-car-fleet", "car-fleet")
    assert s.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert s.carFleet(10, [3], [3]) == 1
    assert s.carFleet(100, [0, 2, 4], [4, 2, 1]) == 1
    rng = random.Random(7)
    for _ in range(200):
        n = rng.randint(1, 8)
        target = rng.randint(n + 1, 30)
        pos = rng.sample(range(target), n)
        spd = [rng.randint(1, 6) for _ in range(n)]
        assert s.carFleet(target, pos, spd) == _car_fleet_ref(target, pos, spd)
