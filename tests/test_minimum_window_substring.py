from helpers import load_solution

PATH = "76-minimum-window-substring/minimum-window-substring.py"


def test_examples():
    sol = load_solution(PATH)
    assert sol.minWindow("ADOBECODEBANC", "ABC") == "BANC"
    assert sol.minWindow("a", "a") == "a"
    assert sol.minWindow("a", "aa") == ""


def test_more():
    sol = load_solution(PATH)
    assert sol.minWindow("ab", "b") == "b"
    assert sol.minWindow("aa", "aa") == "aa"
    assert sol.minWindow("abc", "d") == ""
    assert sol.minWindow("cabwefgewcwaefgcf", "cae") == "cwae"
    assert sol.minWindow("bba", "ab") == "ba"
