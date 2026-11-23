import random

from helpers import (build_list, build_tree, list_nodes, list_to_values, load_solution,
                     make_cycle)

ADD_TWO = "2-add-two-numbers/add-two-numbers.py"
REMOVE_NTH = "19-remove-nth-node-from-end-of-list/remove-nth-node-from-end-of-list.py"
CYCLE_II = "142-linked-list-cycle-ii/linked-list-cycle-ii.py"
REORDER = "143-reorder-list/reorder-list.py"
SORT_LIST = "148-sort-list/sort-list.py"
ISLANDS = "200-number-of-islands/number-of-islands.py"


# ---------- 2. Add Two Numbers ----------

def test_add_two_numbers_examples():
    s = load_solution(ADD_TWO)
    assert list_to_values(s.addTwoNumbers(build_list([2, 4, 3]), build_list([5, 6, 4]))) == [7, 0, 8]
    assert list_to_values(s.addTwoNumbers(build_list([0]), build_list([0]))) == [0]
    assert list_to_values(s.addTwoNumbers(build_list([9, 9, 9, 9, 9, 9, 9]),
                                          build_list([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]


def test_add_two_numbers_carry_out_of_longer_list():
    s = load_solution(ADD_TWO)
    # 1 + 9 -> carry through every digit of the longer list.
    assert list_to_values(s.addTwoNumbers(build_list([1]), build_list([9, 9]))) == [0, 0, 1]


def test_add_two_numbers_random_against_integers():
    s = load_solution(ADD_TWO)
    rng = random.Random(10)
    for _ in range(300):
        a = rng.randint(0, 10 ** rng.randint(0, 12))
        b = rng.randint(0, 10 ** rng.randint(0, 12))
        la = [int(d) for d in str(a)[::-1]]
        lb = [int(d) for d in str(b)[::-1]]
        got = list_to_values(s.addTwoNumbers(build_list(la), build_list(lb)))
        assert int("".join(map(str, got[::-1]))) == a + b


# ---------- 19. Remove Nth Node From End of List ----------

def test_remove_nth_examples():
    s = load_solution(REMOVE_NTH)
    assert list_to_values(s.removeNthFromEnd(build_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert list_to_values(s.removeNthFromEnd(build_list([1]), 1)) == []
    assert list_to_values(s.removeNthFromEnd(build_list([1, 2]), 1)) == [1]
    assert list_to_values(s.removeNthFromEnd(build_list([1, 2]), 2)) == [2]


def test_remove_nth_random_against_list_slicing():
    s = load_solution(REMOVE_NTH)
    rng = random.Random(11)
    for _ in range(300):
        values = [rng.randint(0, 99) for _ in range(rng.randint(1, 20))]
        n = rng.randint(1, len(values))
        expected = values[:len(values) - n] + values[len(values) - n + 1:]
        assert list_to_values(s.removeNthFromEnd(build_list(values), n)) == expected


# ---------- 142. Linked List Cycle II ----------

def test_cycle_ii_examples():
    s = load_solution(CYCLE_II)
    # Collect nodes before linking the cycle: list_nodes would loop forever on a cycle.
    head = build_list([3, 2, 0, -4])
    nodes = list_nodes(head)
    make_cycle(head, 1)
    assert s.detectCycle(head) is nodes[1]

    head = build_list([1, 2])
    nodes = list_nodes(head)
    make_cycle(head, 0)
    assert s.detectCycle(head) is nodes[0]

    assert s.detectCycle(build_list([1])) is None
    assert s.detectCycle(None) is None


def test_cycle_ii_random_positions():
    s = load_solution(CYCLE_II)
    rng = random.Random(12)
    for _ in range(300):
        n = rng.randint(1, 25)
        pos = rng.choice([-1] + list(range(n)))
        head = build_list(list(range(n)))
        nodes = list_nodes(head)
        make_cycle(head, pos)
        result = s.detectCycle(head)
        if pos == -1:
            assert result is None
        else:
            assert result is nodes[pos]


# ---------- 143. Reorder List ----------

def _expected_reorder(values):
    out, i, j = [], 0, len(values) - 1
    while i <= j:
        out.append(values[i])
        if i != j:
            out.append(values[j])
        i += 1
        j -= 1
    return out


def test_reorder_examples():
    s = load_solution(REORDER)
    for values in ([1, 2, 3, 4], [1, 2, 3, 4, 5], [1], [1, 2], [1, 2, 3]):
        head = build_list(values)
        s.reorderList(head)
        assert list_to_values(head) == _expected_reorder(values)


def test_reorder_empty_list_is_noop():
    s = load_solution(REORDER)
    assert s.reorderList(None) is None


def test_reorder_random_against_reference():
    s = load_solution(REORDER)
    rng = random.Random(13)
    for _ in range(300):
        values = [rng.randint(0, 9) for _ in range(rng.randint(1, 20))]
        head = build_list(values)
        s.reorderList(head)
        assert list_to_values(head) == _expected_reorder(values)


# ---------- 148. Sort List ----------

def test_sort_list_examples():
    s = load_solution(SORT_LIST)
    assert list_to_values(s.sortList(build_list([4, 2, 1, 3]))) == [1, 2, 3, 4]
    assert list_to_values(s.sortList(build_list([-1, 5, 3, 4, 0]))) == [-1, 0, 3, 4, 5]
    assert s.sortList(None) is None
    assert list_to_values(s.sortList(build_list([1]))) == [1]


def test_sort_list_random_against_sorted():
    s = load_solution(SORT_LIST)
    rng = random.Random(14)
    for _ in range(300):
        values = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        assert list_to_values(s.sortList(build_list(values))) == sorted(values)


# ---------- 200. Number of Islands ----------

def _grid(rows):
    return [list(r) for r in rows]


def test_islands_examples():
    s = load_solution(ISLANDS)
    assert s.numIslands(_grid(["11110", "11010", "11000", "00000"])) == 1
    assert s.numIslands(_grid(["11000", "11000", "00100", "00011"])) == 3


def test_islands_edge_cases():
    s = load_solution(ISLANDS)
    assert s.numIslands(_grid(["0000", "0000"])) == 0
    assert s.numIslands(_grid(["1"])) == 1
    assert s.numIslands(_grid(["0"])) == 0
    assert s.numIslands(_grid(["101", "010", "101"])) == 5  # diagonal touches do not join


def test_islands_large_all_land_does_not_overflow_stack():
    s = load_solution(ISLANDS)
    assert s.numIslands(_grid(["1" * 300] * 300)) == 1


def test_islands_does_not_mutate_input():
    s = load_solution(ISLANDS)
    grid = _grid(["11", "01"])
    s.numIslands(grid)
    assert grid == [["1", "1"], ["0", "1"]]


def test_islands_random_against_component_labelling():
    s = load_solution(ISLANDS)
    rng = random.Random(15)

    def reference(grid):
        m, n = len(grid), len(grid[0]) if grid else 0
        seen, count = set(), 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i, j) not in seen:
                    count += 1
                    stack = [(i, j)]
                    seen.add((i, j))
                    while stack:
                        r, c = stack.pop()
                        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1" and (nr, nc) not in seen:
                                seen.add((nr, nc))
                                stack.append((nr, nc))
        return count

    for _ in range(300):
        m, n = rng.randint(1, 8), rng.randint(1, 8)
        grid = [[rng.choice("01") for _ in range(n)] for _ in range(m)]
        assert s.numIslands(grid) == reference(grid)
