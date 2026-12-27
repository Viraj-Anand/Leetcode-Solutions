import itertools
import random

from helpers import load_solution


def brute_h_index(citations):
    return max(h for h in range(len(citations) + 1) if sum(c >= h for c in citations) >= h)


def test_h_index():
    h_index = load_solution("274-h-index/h-index.py").hIndex
    assert h_index([3, 0, 6, 1, 5]) == 3
    assert h_index([1, 3, 1]) == 1
    assert h_index([0]) == 0
    assert h_index([100]) == 1
    rng = random.Random(274)
    for _ in range(300):
        c = [rng.randint(0, 12) for _ in range(rng.randint(1, 10))]
        assert h_index(c) == brute_h_index(c)


def test_h_index_ii():
    h_index = load_solution("275-h-index-ii/h-index-ii.py").hIndex
    assert h_index([0, 1, 3, 5, 6]) == 3
    assert h_index([1, 2, 100]) == 2
    assert h_index([0]) == 0
    rng = random.Random(275)
    for _ in range(300):
        c = sorted(rng.randint(0, 12) for _ in range(rng.randint(1, 10)))
        assert h_index(c) == brute_h_index(c)


def brute_add_operators(num, target):
    res = []
    n = len(num)
    for ops in itertools.product(["", "+", "-", "*"], repeat=n - 1):
        expr = num[0] + "".join(o + d for o, d in zip(ops, num[1:]))
        # reject operands with leading zeros
        tokens = expr.replace("+", " ").replace("-", " ").replace("*", " ").split()
        if any(len(t) > 1 and t[0] == "0" for t in tokens):
            continue
        if eval(expr) == target:
            res.append(expr)
    return res


def test_expression_add_operators():
    add = load_solution("282-expression-add-operators/expression-add-operators.py").addOperators
    assert sorted(add("123", 6)) == ["1*2*3", "1+2+3"]
    assert sorted(add("232", 8)) == ["2*3+2", "2+3*2"]
    assert add("3456237490", 9191) == []
    assert sorted(add("105", 5)) == ["1*0+5", "10-5"]
    assert sorted(add("00", 0)) == ["0*0", "0+0", "0-0"]
    assert add("2147483648", -2147483648) == []
    rng = random.Random(282)
    for _ in range(60):
        num = "".join(rng.choice("0123456789") for _ in range(rng.randint(1, 6)))
        target = rng.randint(-30, 100)
        assert sorted(add(num, target)) == sorted(brute_add_operators(num, target))


class ListIterator:
    def __init__(self, nums):
        self.nums = list(nums)
        self.i = 0

    def hasNext(self):
        return self.i < len(self.nums)

    def next(self):
        self.i += 1
        return self.nums[self.i - 1]


def test_peeking_iterator():
    cls = load_solution("284-peeking-iterator/peeking-iterator.py", ListIterator([1, 2, 3]),
                        class_name="PeekingIterator")
    assert cls.next() == 1
    assert cls.peek() == 2
    assert cls.next() == 2
    assert cls.next() == 3
    assert cls.hasNext() is False

    rng = random.Random(284)
    for _ in range(100):
        nums = [rng.randint(1, 50) for _ in range(rng.randint(1, 8))]
        it = load_solution("284-peeking-iterator/peeking-iterator.py", ListIterator(nums),
                           class_name="PeekingIterator")
        pos = 0
        while pos < len(nums):
            assert it.hasNext()
            for _ in range(rng.randint(0, 3)):
                assert it.peek() == nums[pos]
            assert it.next() == nums[pos]
            pos += 1
        assert not it.hasNext()


def brute_life(board):
    m, n = len(board), len(board[0])
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            live = sum(
                board[i + di][j + dj]
                for di in (-1, 0, 1)
                for dj in (-1, 0, 1)
                if (di or dj) and 0 <= i + di < m and 0 <= j + dj < n
            )
            out[i][j] = int(live == 3 or (board[i][j] and live == 2))
    return out


def test_game_of_life():
    life = load_solution("289-game-of-life/game-of-life.py").gameOfLife
    b = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
    assert life(b) is None
    assert b == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]
    b = [[1, 1], [1, 0]]
    life(b)
    assert b == [[1, 1], [1, 1]]
    rng = random.Random(289)
    for _ in range(100):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        b = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        expected = brute_life(b)
        life(b)
        assert b == expected


def test_word_pattern():
    wp = load_solution("290-word-pattern/word-pattern.py").wordPattern
    assert wp("abba", "dog cat cat dog") is True
    assert wp("abba", "dog cat cat fish") is False
    assert wp("aaaa", "dog cat cat dog") is False
    assert wp("abba", "dog dog dog dog") is False
    assert wp("aaa", "aa aa aa aa") is False
    assert wp("a", "dog") is True
    rng = random.Random(290)
    for _ in range(300):
        n = rng.randint(1, 6)
        pat = "".join(rng.choice("abc") for _ in range(n))
        words = [rng.choice(["x", "y", "z"]) for _ in range(n)]
        pairs = set(zip(pat, words))
        expected = len({p for p, _ in pairs}) == len(pairs) == len({w for _, w in pairs})
        assert wp(pat, " ".join(words)) is expected


def test_nim_game():
    win = load_solution("292-nim-game/nim-game.py").canWinNim
    assert win(4) is False
    assert win(1) is True
    assert win(2 ** 31 - 1) is True
    # brute-force game DP
    wins = [False] * 40
    for n in range(1, 40):
        wins[n] = any(not wins[n - k] for k in (1, 2, 3) if n - k >= 0)
    for n in range(1, 40):
        assert win(n) is wins[n]


def test_bulls_and_cows():
    hint = load_solution("299-bulls-and-cows/bulls-and-cows.py").getHint
    assert hint("1807", "7810") == "1A3B"
    assert hint("1123", "0111") == "1A1B"
    assert hint("1", "0") == "0A0B"
    assert hint("11", "11") == "2A0B"
    rng = random.Random(299)
    for _ in range(300):
        n = rng.randint(1, 8)
        s = "".join(rng.choice("0123") for _ in range(n))
        g = "".join(rng.choice("0123") for _ in range(n))
        bulls = sum(a == b for a, b in zip(s, g))
        rs = [a for a, b in zip(s, g) if a != b]
        rg = [b for a, b in zip(s, g) if a != b]
        cows = 0
        for d in rg:
            if d in rs:
                rs.remove(d)
                cows += 1
        assert hint(s, g) == f"{bulls}A{cows}B"
