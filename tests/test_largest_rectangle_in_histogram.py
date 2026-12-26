from helpers import load_solution

PATH = "84-largest-rectangle-in-histogram/largest-rectangle-in-histogram.py"


def brute(h):
    return max((min(h[i:j + 1]) * (j - i + 1) for i in range(len(h)) for j in range(i, len(h))), default=0)


def test_examples():
    sol = load_solution(PATH)
    assert sol.largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10
    assert sol.largestRectangleArea([2, 4]) == 4


def test_edges():
    sol = load_solution(PATH)
    assert sol.largestRectangleArea([]) == 0
    assert sol.largestRectangleArea([0]) == 0
    assert sol.largestRectangleArea([5]) == 5
    assert sol.largestRectangleArea([3, 3, 3]) == 9
    assert sol.largestRectangleArea([1, 2, 3, 4, 5]) == 9
    assert sol.largestRectangleArea([5, 4, 3, 2, 1]) == 9
    assert sol.largestRectangleArea([2, 1, 2]) == 3


def test_matches_brute_force():
    import random
    sol = load_solution(PATH)
    rng = random.Random(0)
    for _ in range(200):
        h = [rng.randint(0, 9) for _ in range(rng.randint(1, 12))]
        assert sol.largestRectangleArea(list(h)) == brute(h)
