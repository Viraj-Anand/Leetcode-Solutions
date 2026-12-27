import random

from helpers import build_list, list_to_values, list_nodes, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_number_of_digit_one():
    s = _sol("233-number-of-digit-one", "number-of-digit-one")
    assert s.countDigitOne(13) == 6
    assert s.countDigitOne(0) == 0
    assert s.countDigitOne(1) == 1
    assert s.countDigitOne(100) == 21
    assert s.countDigitOne(1410065408) == 1737167499
    for n in random.Random(1).sample(range(0, 5000), 60):
        assert s.countDigitOne(n) == sum(str(i).count("1") for i in range(n + 1))


def test_delete_node_in_a_linked_list():
    s = _sol("237-delete-node-in-a-linked-list", "delete-node-in-a-linked-list")
    head = build_list([4, 5, 1, 9])
    s.deleteNode(list_nodes(head)[1])
    assert list_to_values(head) == [4, 1, 9]
    head = build_list([4, 5, 1, 9])
    s.deleteNode(list_nodes(head)[2])
    assert list_to_values(head) == [4, 5, 9]
    head = build_list([1, 2])
    s.deleteNode(head)
    assert list_to_values(head) == [2]


def _brute_ways(expr):
    if expr.isdigit():
        return [int(expr)]
    out = []
    for i, c in enumerate(expr):
        if c in "+-*":
            for a in _brute_ways(expr[:i]):
                for b in _brute_ways(expr[i + 1:]):
                    out.append({"+": a + b, "-": a - b, "*": a * b}[c])
    return out


def test_different_ways_to_add_parentheses():
    s = _sol("241-different-ways-to-add-parentheses", "different-ways-to-add-parentheses")
    assert sorted(s.diffWaysToCompute("2-1-1")) == [0, 2]
    assert sorted(s.diffWaysToCompute("2*3-4*5")) == [-34, -14, -10, -10, 10]
    assert s.diffWaysToCompute("7") == [7]
    assert s.diffWaysToCompute("15") == [15]
    assert sorted(s.diffWaysToCompute("1+2*3-4")) == sorted(_brute_ways("1+2*3-4"))


def test_add_digits():
    s = _sol("258-add-digits", "add-digits")
    assert s.addDigits(38) == 2
    assert s.addDigits(0) == 0
    assert s.addDigits(9) == 9
    assert s.addDigits(2**31 - 1) == 1
    for n in range(0, 2000):
        m = n
        while m >= 10:
            m = sum(map(int, str(m)))
        assert s.addDigits(n) == m


def test_single_number_iii():
    s = _sol("260-single-number-iii", "single-number-iii")
    assert sorted(s.singleNumber([1, 2, 1, 3, 2, 5])) == [3, 5]
    assert sorted(s.singleNumber([-1, 0])) == [-1, 0]
    assert sorted(s.singleNumber([0, 1])) == [0, 1]
    rng = random.Random(7)
    for _ in range(50):
        vals = rng.sample(range(-100, 100), 6)
        nums = vals[:2] + vals[2:] * 2
        rng.shuffle(nums)
        assert sorted(s.singleNumber(nums)) == sorted(vals[:2])


def test_ugly_number():
    s = _sol("263-ugly-number", "ugly-number")
    assert s.isUgly(6) is True
    assert s.isUgly(1) is True
    assert s.isUgly(14) is False
    assert s.isUgly(0) is False
    assert s.isUgly(-6) is False
    assert s.isUgly(30) is True
    assert s.isUgly(2**31 - 1) is False
    assert s.isUgly(2**30) is True


def test_ugly_number_ii():
    s = _sol("264-ugly-number-ii", "ugly-number-ii")
    assert [s.nthUglyNumber(i) for i in range(1, 13)] == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16]
    assert s.nthUglyNumber(1690) == 2123366400
    check = _sol("263-ugly-number", "ugly-number")
    got = [s.nthUglyNumber(i) for i in range(1, 101)]
    expected, i = [], 1
    while len(expected) < 100:
        if check.isUgly(i):
            expected.append(i)
        i += 1
    assert got == expected


def test_integer_to_english_words():
    s = _sol("273-integer-to-english-words", "integer-to-english-words")
    assert s.numberToWords(0) == "Zero"
    assert s.numberToWords(123) == "One Hundred Twenty Three"
    assert s.numberToWords(12345) == "Twelve Thousand Three Hundred Forty Five"
    assert s.numberToWords(1234567) == "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
    assert s.numberToWords(1000000) == "One Million"
    assert s.numberToWords(100) == "One Hundred"
    assert s.numberToWords(10) == "Ten"
    assert s.numberToWords(1000010) == "One Million Ten"
    assert s.numberToWords(2**31 - 1) == (
        "Two Billion One Hundred Forty Seven Million Four Hundred Eighty Three Thousand "
        "Six Hundred Forty Seven")
