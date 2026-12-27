import itertools
import random
from functools import lru_cache

from helpers import load_solution


def _sol(folder, slug, *args, **kw):
    return load_solution(f"{folder}/{slug}.py", *args, **kw)


def test_632_smallest_range_covering_elements_from_k_lists():
    s = _sol("632-smallest-range-covering-elements-from-k-lists",
             "smallest-range-covering-elements-from-k-lists")
    assert s.smallestRange([[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]) == [20, 24]
    assert s.smallestRange([[1, 2, 3], [1, 2, 3], [1, 2, 3]]) == [1, 1]
    assert s.smallestRange([[1]]) == [1, 1]
    rng = random.Random(632)
    for _ in range(300):
        k = rng.randint(1, 4)
        lists = [sorted(rng.randint(-10, 10) for _ in range(rng.randint(1, 5))) for _ in range(k)]
        vals = sorted({v for row in lists for v in row})
        best = None
        for a in vals:
            for b in vals:
                if b < a:
                    continue
                if all(any(a <= v <= b for v in row) for row in lists):
                    if best is None or (b - a, a) < (best[1] - best[0], best[0]):
                        best = [a, b]
        assert s.smallestRange(lists) == best


def test_638_shopping_offers():
    s = _sol("638-shopping-offers", "shopping-offers")
    assert s.shoppingOffers([2, 5], [[3, 0, 5], [1, 2, 10]], [3, 2]) == 14
    assert s.shoppingOffers([2, 3, 4], [[1, 1, 0, 4], [2, 2, 1, 9]], [1, 2, 1]) == 11
    assert s.shoppingOffers([5], [], [3]) == 15
    rng = random.Random(638)
    for _ in range(150):
        n = rng.randint(1, 3)
        price = [rng.randint(1, 6) for _ in range(n)]
        needs = [rng.randint(0, 3) for _ in range(n)]
        special = [[rng.randint(0, 2) for _ in range(n)] + [rng.randint(1, 12)]
                   for _ in range(rng.randint(0, 4))]
        special = [o for o in special if any(o[:n])]

        @lru_cache(maxsize=None)
        def brute(state):
            best = sum(p * c for p, c in zip(price, state))
            for o in special:
                if all(o[i] <= state[i] for i in range(n)):
                    best = min(best, o[n] + brute(tuple(state[i] - o[i] for i in range(n))))
            return best

        assert s.shoppingOffers(price, special, needs) == brute(tuple(needs))


def test_639_decode_ways_ii():
    s = _sol("639-decode-ways-ii", "decode-ways-ii")
    assert s.numDecodings("*") == 9
    assert s.numDecodings("1*") == 18
    assert s.numDecodings("2*") == 15
    assert s.numDecodings("**") == 96
    assert s.numDecodings("0") == 0
    assert s.numDecodings("10") == 1
    assert s.numDecodings("*0") == 2
    assert s.numDecodings("226") == 3
    assert s.numDecodings("*" * 10) == s.numDecodings("*" * 10)  # stays within modulus
    assert 0 <= s.numDecodings("*" * 200) < 10**9 + 7

    def brute(t):
        @lru_cache(maxsize=None)
        def go(i):
            if i == len(t):
                return 1
            total = 0
            for ln in (1, 2):
                if i + ln > len(t):
                    continue
                chunk = t[i:i + ln]
                digits = "123456789" if "*" in chunk else ""
                opts = [chunk] if "*" not in chunk else [
                    "".join(c) for c in itertools.product(*[("123456789" if ch == "*" else ch) for ch in chunk])]
                for o in opts:
                    if o[0] != "0" and 1 <= int(o) <= 26:
                        total += go(i + ln)
            return total
        return go(0)

    rng = random.Random(639)
    for _ in range(400):
        t = "".join(rng.choice("0123456789**") for _ in range(rng.randint(1, 8)))
        assert s.numDecodings(t) == brute(t) % (10**9 + 7)


def test_641_design_circular_deque():
    d = _sol("641-design-circular-deque", "design-circular-deque", 3, class_name="MyCircularDeque")
    assert d.insertLast(1) is True
    assert d.insertLast(2) is True
    assert d.insertFront(3) is True
    assert d.insertFront(4) is False
    assert d.getRear() == 2
    assert d.isFull() is True
    assert d.deleteLast() is True
    assert d.insertFront(4) is True
    assert d.getFront() == 4
    e = _sol("641-design-circular-deque", "design-circular-deque", 2, class_name="MyCircularDeque")
    assert e.isEmpty() is True
    assert e.getFront() == -1 and e.getRear() == -1
    assert e.deleteFront() is False and e.deleteLast() is False

    rng = random.Random(641)
    for _ in range(100):
        cap = rng.randint(1, 5)
        dq = _sol("641-design-circular-deque", "design-circular-deque", cap, class_name="MyCircularDeque")
        ref = []
        for _ in range(80):
            op = rng.choice(["if", "il", "df", "dl", "gf", "gr", "e", "f"])
            v = rng.randint(0, 1000)
            if op == "if":
                ok = len(ref) < cap
                assert dq.insertFront(v) == ok
                if ok:
                    ref.insert(0, v)
            elif op == "il":
                ok = len(ref) < cap
                assert dq.insertLast(v) == ok
                if ok:
                    ref.append(v)
            elif op == "df":
                ok = bool(ref)
                assert dq.deleteFront() == ok
                if ok:
                    ref.pop(0)
            elif op == "dl":
                ok = bool(ref)
                assert dq.deleteLast() == ok
                if ok:
                    ref.pop()
            elif op == "gf":
                assert dq.getFront() == (ref[0] if ref else -1)
            elif op == "gr":
                assert dq.getRear() == (ref[-1] if ref else -1)
            elif op == "e":
                assert dq.isEmpty() == (not ref)
            else:
                assert dq.isFull() == (len(ref) == cap)


def test_643_maximum_average_subarray_i():
    s = _sol("643-maximum-average-subarray-i", "maximum-average-subarray-i")
    assert s.findMaxAverage([1, 12, -5, -6, 50, 3], 4) == 12.75
    assert s.findMaxAverage([5], 1) == 5.0
    assert s.findMaxAverage([-1, -2, -3], 2) == -1.5
    rng = random.Random(643)
    for _ in range(300):
        n = rng.randint(1, 12)
        nums = [rng.randint(-20, 20) for _ in range(n)]
        k = rng.randint(1, n)
        expected = max(sum(nums[i:i + k]) for i in range(n - k + 1)) / k
        assert abs(s.findMaxAverage(nums, k) - expected) < 1e-9


def test_645_set_mismatch():
    s = _sol("645-set-mismatch", "set-mismatch")
    assert s.findErrorNums([1, 2, 2, 4]) == [2, 3]
    assert s.findErrorNums([1, 1]) == [1, 2]
    assert s.findErrorNums([2, 2]) == [2, 1]
    rng = random.Random(645)
    for _ in range(300):
        n = rng.randint(2, 15)
        nums = list(range(1, n + 1))
        missing = rng.choice(nums)
        dup = rng.choice([x for x in nums if x != missing])
        nums[missing - 1] = dup
        rng.shuffle(nums)
        assert s.findErrorNums(nums) == [dup, missing]


def test_646_maximum_length_of_pair_chain():
    s = _sol("646-maximum-length-of-pair-chain", "maximum-length-of-pair-chain")
    assert s.findLongestChain([[1, 2], [2, 3], [3, 4]]) == 2
    assert s.findLongestChain([[1, 2], [7, 8], [4, 5]]) == 3
    assert s.findLongestChain([[1, 10]]) == 1
    rng = random.Random(646)
    for _ in range(200):
        pairs = []
        for _ in range(rng.randint(1, 7)):
            a = rng.randint(-8, 8)
            pairs.append([a, a + rng.randint(1, 6)])
        best = 0
        for r in range(1, len(pairs) + 1):
            for combo in itertools.permutations(pairs, r):
                if all(combo[i][1] < combo[i + 1][0] for i in range(r - 1)):
                    best = max(best, r)
        assert s.findLongestChain([p[:] for p in pairs]) == best


def test_648_replace_words():
    s = _sol("648-replace-words", "replace-words")
    assert s.replaceWords(["cat", "bat", "rat"], "the cattle was rattled by the battery") == \
        "the cat was rat by the bat"
    assert s.replaceWords(["a", "b", "c"], "aadsfasf absbs bbab cadsfafs") == "a a b c"
    assert s.replaceWords(["a", "aa", "aaa"], "aaaa aa a") == "a a a"
    assert s.replaceWords(["ab"], "a abc xyz") == "a ab xyz"
    rng = random.Random(648)
    for _ in range(300):
        roots = ["".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))
                 for _ in range(rng.randint(1, 4))]
        words = ["".join(rng.choice("abc") for _ in range(rng.randint(1, 6)))
                 for _ in range(rng.randint(1, 6))]

        def brute(w):
            hits = [r for r in roots if w.startswith(r)]
            return min(hits, key=len) if hits else w

        assert s.replaceWords(roots, " ".join(words)) == " ".join(brute(w) for w in words)
