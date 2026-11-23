# Progress Report

## Scope decision

Option (a): add tests for every untested Python solution. The repo has 57 tracked Python solutions. 20 were already covered by the three existing test files, which leaves **37 untested solutions**. The reviewer's "~50" count was inaccurate. All 37 now have tests in `tests/test_remaining_problems.py`.

## Solutions changed

| File | Change | Reason |
|---|---|---|
| `300-longest-increasing-subsequence/longest-increasing-subsequence.py` | `max(dp)` → `max(dp, default=0)` | Crashed with `ValueError` on empty input. |
| `435-non-overlapping-intervals/non-overlapping-intervals.py` | Added `if n==0: return 0` | Crashed with `IndexError` on empty input. |
| `637-average-of-levels-in-binary-tree/average-of-levels-in-binary-tree.py` | `return root` → `return []` | Returned `None` for an empty tree, but the return type is `List[float]`. |
| `8-string-to-integer-atoi/string-to-integer-atoi.py` | `isdigit()` → `i in "0123456789"` | `isdigit()` accepts characters such as `²`, which made `int()` raise `ValueError`. |
| `322-coin-change/coin-change.py` | Recursive memo → iterative bottom-up DP | Large amounts exceeded the recursion limit. Same results, no recursion. |
| `234-palindrome-linked-list/palindrome-linked-list.py` | Reverses the second half back after comparing | The caller's list was left reversed (mutated). |

## Tests added

- `tests/test_remaining_problems.py`: **80 tests** covering the 37 previously untested solutions: 203, 206, 207, 210, 2132, 217, 226, 230, 234, 235, 24, 268, 283, 300, 303, 322, 328, 377, 378, 389, 417, 435, 442, 448, 452, 56, 57, 572, 61, 637, 70, 8, 83, 882, 908, 92, 98.
- Randomized checks use seeded `random.Random(seed)` against independent references (bisect for LIS, brute force for intervals, DFS for cycles, DP for coin change and combination sum).
- `tests/helpers.py`: `load_solution` now accepts `class_name` and injects `List` and `Optional` into loaded modules.
- Existing tests, unchanged: `tests/test_array_and_string_problems.py` (14), `tests/test_tree_and_graph_problems.py` (16), `tests/test_linked_list_and_grid_problems.py` (17). Baseline: 47 passed.

## Repo configuration

- `pytest.ini` (repo root): `[pytest]`, `testpaths = tests`, `pythonpath = tests`.
- `.gitignore`: `__pycache__/`, `*.pyc`, `.pytest_cache/`.
- Untracked 24 `__pycache__/*.pyc` files with `git rm -r --cached`. `git ls-files | grep __pycache__` now prints nothing.

## Commands run

```
$ python -m pytest -q          (after first test file was written)
10 failed, 117 passed
```
Failures diagnosed as: 435 (empty input), 300 (empty input), 637 (empty tree), 8 (`²` digit), 234 (input mutated), 322 (recursion depth), 442 (test generator broke the at-most-twice constraint), 378 (test generator built rows that were not column-sorted).

Fixes applied, then:

```
$ python -m pytest -q
127 passed in 0.63s
```

```
$ python -m pytest -v        (final, last lines)
============================= 127 passed in 0.73s =============================
```

```
$ python -m pytest --collect-only -q   (tests per file)
14 tests/test_array_and_string_problems.py
17 tests/test_linked_list_and_grid_problems.py
80 tests/test_remaining_problems.py
16 tests/test_tree_and_graph_problems.py
```

```
$ git ls-files | grep __pycache__     (no output; 0 tracked)
```

## Excluded or out of scope

- `SQL50-solutions/`: SQL only, no Python, so no pytest harness applies. Not changed.
- Other public repos: not accessible from this workspace. Not changed.

## Known gaps (not addressed)

- `56-merge-intervals`: suspicious `return -1` branch and it mutates the input list. Not changed and not tested for these behaviors.
- `283-move-zeroes`: returns `nums`, while LeetCode expects `None`. Tests check only the mutated list.
- `207`, `210`, `452`, `637`: use `list.pop(0)` for queues (O(n²) on wide inputs). Correct but not optimized.
