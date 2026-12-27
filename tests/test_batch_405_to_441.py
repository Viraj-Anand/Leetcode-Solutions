import random

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_convert_a_number_to_hexadecimal():
    s = _sol("405-convert-a-number-to-hexadecimal", "convert-a-number-to-hexadecimal")
    assert s.toHex(26) == "1a"
    assert s.toHex(-1) == "ffffffff"
    assert s.toHex(0) == "0"
    assert s.toHex(-2**31) == "80000000"
    assert s.toHex(2**31 - 1) == "7fffffff"
    for n in random.Random(1).sample(range(-2**31, 2**31), 200):
        assert s.toHex(n) == format(n & 0xFFFFFFFF, "x")


def test_arithmetic_slices():
    s = _sol("413-arithmetic-slices", "arithmetic-slices")
    assert s.numberOfArithmeticSlices([1, 2, 3, 4]) == 3
    assert s.numberOfArithmeticSlices([1]) == 0
    assert s.numberOfArithmeticSlices([1, 2]) == 0
    assert s.numberOfArithmeticSlices([1, 3, 5, 7, 9]) == 6
    assert s.numberOfArithmeticSlices([1, 2, 4, 5, 6, 8]) == 1
    rng = random.Random(2)
    for _ in range(100):
        a = [rng.randint(0, 4) for _ in range(rng.randint(0, 12))]
        brute = sum(1 for i in range(len(a)) for j in range(i + 2, len(a))
                    if len({a[k + 1] - a[k] for k in range(i, j)}) == 1)
        assert s.numberOfArithmeticSlices(a) == brute


def test_third_maximum_number():
    s = _sol("414-third-maximum-number", "third-maximum-number")
    assert s.thirdMax([3, 2, 1]) == 1
    assert s.thirdMax([1, 2]) == 2
    assert s.thirdMax([2, 2, 3, 1]) == 1
    assert s.thirdMax([1, 1, 2]) == 2
    assert s.thirdMax([5]) == 5
    assert s.thirdMax([-2**31, 1, 2]) == -2**31
    rng = random.Random(3)
    for _ in range(100):
        a = [rng.randint(-5, 5) for _ in range(rng.randint(1, 10))]
        d = sorted(set(a), reverse=True)
        assert s.thirdMax(a) == (d[2] if len(d) >= 3 else d[0])


def test_battleships_in_a_board():
    s = _sol("419-battleships-in-a-board", "battleships-in-a-board")
    assert s.countBattleships([["X", ".", ".", "X"], [".", ".", ".", "X"], [".", ".", ".", "X"]]) == 2
    assert s.countBattleships([["."]]) == 0
    assert s.countBattleships([["X"]]) == 1
    assert s.countBattleships([["X", "X", "X"], [".", ".", "."], ["X", ".", "X"]]) == 3
    assert s.countBattleships([["X", ".", "X"], ["X", ".", "X"]]) == 2


def test_maximum_xor_of_two_numbers_in_an_array():
    s = _sol("421-maximum-xor-of-two-numbers-in-an-array", "maximum-xor-of-two-numbers-in-an-array")
    assert s.findMaximumXOR([3, 10, 5, 25, 2, 8]) == 28
    assert s.findMaximumXOR([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]) == 127
    assert s.findMaximumXOR([0]) == 0
    assert s.findMaximumXOR([5, 5]) == 0
    assert s.findMaximumXOR([2**31 - 1, 0]) == 2**31 - 1
    rng = random.Random(4)
    for _ in range(100):
        a = [rng.randint(0, 1000) for _ in range(rng.randint(1, 15))]
        assert s.findMaximumXOR(a) == max(x ^ y for x in a for y in a)


def test_reconstruct_original_digits_from_english():
    s = _sol("423-reconstruct-original-digits-from-english", "reconstruct-original-digits-from-english")
    assert s.originalDigits("owoztneoer") == "012"
    assert s.originalDigits("fviefuro") == "45"
    assert s.originalDigits("") == ""
    words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    rng = random.Random(5)
    for _ in range(100):
        digits = sorted(rng.randint(0, 9) for _ in range(rng.randint(1, 20)))
        letters = list("".join(words[d] for d in digits))
        rng.shuffle(letters)
        assert s.originalDigits("".join(letters)) == "".join(map(str, digits))


def test_find_right_interval():
    s = _sol("436-find-right-interval", "find-right-interval")
    assert s.findRightInterval([[1, 2]]) == [-1]
    assert s.findRightInterval([[3, 4], [2, 3], [1, 2]]) == [-1, 0, 1]
    assert s.findRightInterval([[1, 4], [2, 3], [3, 4]]) == [-1, 2, -1]
    assert s.findRightInterval([[1, 1]]) == [0]
    rng = random.Random(6)
    for _ in range(100):
        starts = rng.sample(range(-20, 20), rng.randint(1, 10))
        iv = [[st, st + rng.randint(0, 8)] for st in starts]
        exp = []
        for _, e in iv:
            c = [(st, j) for j, (st, _) in enumerate(iv) if st >= e]
            exp.append(min(c)[1] if c else -1)
        assert s.findRightInterval(iv) == exp


def test_arranging_coins():
    s = _sol("441-arranging-coins", "arranging-coins")
    assert s.arrangeCoins(5) == 2
    assert s.arrangeCoins(8) == 3
    assert s.arrangeCoins(1) == 1
    assert s.arrangeCoins(2**31 - 1) == 65535
    for n in range(1, 200):
        k = 0
        while (k + 1) * (k + 2) // 2 <= n:
            k += 1
        assert s.arrangeCoins(n) == k
