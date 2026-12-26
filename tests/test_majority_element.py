from helpers import load_solution

PATH = "169-majority-element/majority-element.py"


def test_examples():
    sol = load_solution(PATH)
    assert sol.majorityElement([3, 2, 3]) == 3
    assert sol.majorityElement([2, 2, 1, 1, 1, 2, 2]) == 2


def test_edges():
    sol = load_solution(PATH)
    assert sol.majorityElement([1]) == 1
    assert sol.majorityElement([-1, -1, 5]) == -1
    assert sol.majorityElement([1, 2, 2]) == 2
    assert sol.majorityElement([7, 7, 7, 7]) == 7
    assert sol.majorityElement([1, 2, 3, 3, 3]) == 3
