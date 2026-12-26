from itertools import combinations

from helpers import load_solution


def test_generate_parentheses():
    sol = load_solution("22-generate-parentheses/generate-parentheses.py")
    assert sorted(sol.generateParenthesis(3)) == sorted(
        ["((()))", "(()())", "(())()", "()(())", "()()()"]
    )
    assert sol.generateParenthesis(1) == ["()"]
    assert len(sol.generateParenthesis(8)) == 1430


def test_subsets():
    sol = load_solution("78-subsets/subsets.py")
    got = sol.subsets([1, 2, 3])
    expected = [list(c) for r in range(4) for c in combinations([1, 2, 3], r)]
    assert sorted(map(sorted, got)) == sorted(map(sorted, expected))
    assert sorted(sol.subsets([0])) == [[], [0]]
    assert len(sol.subsets(list(range(10)))) == 1024


def test_decode_ways():
    sol = load_solution("91-decode-ways/decode-ways.py")
    assert sol.numDecodings("12") == 2
    assert sol.numDecodings("226") == 3
    assert sol.numDecodings("06") == 0
    assert sol.numDecodings("0") == 0
    assert sol.numDecodings("10") == 1
    assert sol.numDecodings("100") == 0
    assert sol.numDecodings("2101") == 1
    assert sol.numDecodings("1" * 5) == 8


def test_valid_palindrome():
    sol = load_solution("125-valid-palindrome/valid-palindrome.py")
    assert sol.isPalindrome("A man, a plan, a canal: Panama") is True
    assert sol.isPalindrome("race a car") is False
    assert sol.isPalindrome(" ") is True
    assert sol.isPalindrome("0P") is False
    assert sol.isPalindrome(".,") is True


def test_find_min_rotated():
    sol = load_solution(
        "153-find-minimum-in-rotated-sorted-array/find-minimum-in-rotated-sorted-array.py"
    )
    assert sol.findMin([3, 4, 5, 1, 2]) == 1
    assert sol.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert sol.findMin([11, 13, 15, 17]) == 11
    assert sol.findMin([1]) == 1
    assert sol.findMin([2, 1]) == 1
    base = list(range(-3, 8))
    for k in range(len(base)):
        assert sol.findMin(base[k:] + base[:k]) == -3


def test_product_except_self():
    sol = load_solution("238-product-of-array-except-self/product-of-array-except-self.py")
    assert sol.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert sol.productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert sol.productExceptSelf([2, 3]) == [3, 2]
    assert sol.productExceptSelf([0, 0, 2]) == [0, 0, 0]


def test_top_k_frequent():
    sol = load_solution("347-top-k-frequent-elements/top-k-frequent-elements.py")
    assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sol.topKFrequent([1], 1) == [1]
    assert sorted(sol.topKFrequent([4, 4, 4, 5, 5, 6, -1, -1, -1, -1], 3)) == [-1, 4, 5]


def test_time_map():
    tm = load_solution(
        "981-time-based-key-value-store/time-based-key-value-store.py",
        class_name="TimeMap",
    )
    tm.set("foo", "bar", 1)
    assert tm.get("foo", 1) == "bar"
    assert tm.get("foo", 3) == "bar"
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 4) == "bar2"
    assert tm.get("foo", 5) == "bar2"
    assert tm.get("foo", 3) == "bar"
    assert tm.get("foo", 0) == ""
    assert tm.get("missing", 10) == ""
