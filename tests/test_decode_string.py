from helpers import load_solution

PATH = "394-decode-string/decode-string.py"


def test_examples():
    sol = load_solution(PATH)
    assert sol.decodeString("3[a]2[bc]") == "aaabcbc"
    assert sol.decodeString("3[a2[c]]") == "accaccacc"
    assert sol.decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"


def test_edges():
    sol = load_solution(PATH)
    assert sol.decodeString("") == ""
    assert sol.decodeString("abc") == "abc"
    assert sol.decodeString("1[a]") == "a"
    assert sol.decodeString("10[a]") == "a" * 10
    assert sol.decodeString("abc3[cd]xyz") == "abccdcdcdxyz"
    assert sol.decodeString("2[a2[b2[c]]]") == "abccbccabccbcc"
