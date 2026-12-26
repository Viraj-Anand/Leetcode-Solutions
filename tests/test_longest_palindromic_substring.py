from helpers import load_solution

PATH = "5-longest-palindromic-substring/longest-palindromic-substring.py"


def test_examples():
    sol = load_solution(PATH)
    assert sol.longestPalindrome("babad") in ("bab", "aba")
    assert sol.longestPalindrome("cbbd") == "bb"


def test_edges():
    sol = load_solution(PATH)
    assert sol.longestPalindrome("") == ""
    assert sol.longestPalindrome("a") == "a"
    assert sol.longestPalindrome("ac") in ("a", "c")
    assert sol.longestPalindrome("aaaa") == "aaaa"
    assert sol.longestPalindrome("xabbay") == "abba"
    assert sol.longestPalindrome("racecar") == "racecar"
