import itertools
import random

from helpers import load_solution


def test_fraction_to_recurring_decimal():
    f = load_solution("166-fraction-to-recurring-decimal/fraction-to-recurring-decimal.py").fractionToDecimal
    assert f(1, 2) == "0.5"
    assert f(2, 1) == "2"
    assert f(4, 333) == "0.(012)"
    assert f(1, 6) == "0.1(6)"
    assert f(0, 5) == "0"
    assert f(-1, 2) == "-0.5"
    assert f(1, -2) == "-0.5"
    assert f(-1, -2) == "0.5"
    assert f(-50, 8) == "-6.25"
    assert f(1, 3) == "0.(3)"
    assert f(-2147483648, -1) == "2147483648"
    assert f(-1, -2147483648) == "0.0000000004656612873077392578125"
    assert f(1, 7) == "0.(142857)"


def test_excel_sheet_column_title():
    f = load_solution("168-excel-sheet-column-title/excel-sheet-column-title.py").convertToTitle
    assert [f(n) for n in (1, 26, 27, 28, 52, 53, 701, 702, 703)] == ["A", "Z", "AA", "AB", "AZ", "BA", "ZY", "ZZ", "AAA"]
    assert f(2147483647) == "FXSHRXW"


def test_excel_sheet_column_number():
    f = load_solution("171-excel-sheet-column-number/excel-sheet-column-number.py").titleToNumber
    assert [f(s) for s in ("A", "Z", "AA", "AB", "ZY", "ZZ", "AAA")] == [1, 26, 27, 28, 701, 702, 703]
    assert f("FXSHRXW") == 2147483647
    title = load_solution("168-excel-sheet-column-title/excel-sheet-column-title.py").convertToTitle
    for n in list(range(1, 2000)) + [10**6, 2147483647]:
        assert f(title(n)) == n


def test_factorial_trailing_zeroes():
    f = load_solution("172-factorial-trailing-zeroes/factorial-trailing-zeroes.py").trailingZeroes
    assert [f(n) for n in (0, 1, 3, 5, 25, 100, 10000)] == [0, 0, 0, 1, 6, 24, 2499]
    import math
    for n in range(0, 300):
        s = str(math.factorial(n))
        assert f(n) == len(s) - len(s.rstrip("0"))


def test_dungeon_game():
    f = load_solution("174-dungeon-game/dungeon-game.py").calculateMinimumHP
    assert f([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]) == 7
    assert f([[0]]) == 1
    assert f([[-5]]) == 6
    assert f([[100]]) == 1
    assert f([[1, -3, 3], [0, -2, 0], [-3, -3, -3]]) == 3
    assert f([[0, -3]]) == 4
    assert f([[0], [-3]]) == 4

    def brute(d):
        m, n = len(d), len(d[0])
        best = None
        for moves in set(itertools.permutations("R" * (n - 1) + "D" * (m - 1))):
            i = j = 0
            s = d[0][0]
            low = s
            for mv in moves:
                if mv == "R":
                    j += 1
                else:
                    i += 1
                s += d[i][j]
                low = min(low, s)
            need = max(1, 1 - low)
            best = need if best is None else min(best, need)
        return best

    rng = random.Random(1)
    for _ in range(100):
        m, n = rng.randint(1, 4), rng.randint(1, 4)
        d = [[rng.randint(-10, 10) for _ in range(n)] for _ in range(m)]
        assert f(d) == brute(d)


def test_largest_number():
    f = load_solution("179-largest-number/largest-number.py").largestNumber
    assert f([10, 2]) == "210"
    assert f([3, 30, 34, 5, 9]) == "9534330"
    assert f([0, 0]) == "0"
    assert f([0]) == "0"
    assert f([1]) == "1"
    assert f([121, 12]) == "12121"
    assert f([824, 8247]) == "8248247"
    assert f([10, 100, 1]) == "110100"


def test_repeated_dna_sequences():
    f = load_solution("187-repeated-dna-sequences/repeated-dna-sequences.py").findRepeatedDnaSequences
    assert set(f("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT")) == {"AAAAACCCCC", "CCCCCAAAAA"}
    assert f("AAAAAAAAAAAAA") == ["AAAAAAAAAA"]
    assert f("ACGT") == []
    assert f("AAAAAAAAAA") == []
    assert f("") == []
    r = f("AAAAAAAAAAAAAAAAAAAAAAAAA")
    assert len(r) == len(set(r)) == 1


def test_best_time_to_buy_and_sell_stock_iv():
    f = load_solution("188-best-time-to-buy-and-sell-stock-iv/best-time-to-buy-and-sell-stock-iv.py").maxProfit
    assert f(2, [2, 4, 1]) == 2
    assert f(2, [3, 2, 6, 5, 0, 3]) == 7
    assert f(0, [1, 2, 3]) == 0
    assert f(1, []) == 0
    assert f(1, [5]) == 0
    assert f(100, [1, 2, 3, 4, 5]) == 4
    assert f(1, [7, 6, 4, 3, 1]) == 0

    def brute(k, p):
        # exhaustive DP over (day, transactions left, holding)
        from functools import lru_cache

        @lru_cache(None)
        def go(i, t, hold):
            if i == len(p) or (t == 0 and not hold):
                return 0
            best = go(i + 1, t, hold)
            if hold:
                best = max(best, p[i] + go(i + 1, t - 1, False))
            elif t > 0:
                best = max(best, -p[i] + go(i + 1, t, True))
            return best
        return go(0, k, False)

    rng = random.Random(2)
    for _ in range(200):
        n = rng.randint(0, 9)
        p = [rng.randint(0, 10) for _ in range(n)]
        k = rng.randint(0, 5)
        assert f(k, p) == brute(k, tuple(p)), (k, p)
