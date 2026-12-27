"""Tests for 820-827."""
import random

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_820():
    s = _sol("820-short-encoding-of-words", "short-encoding-of-words")
    assert s.minimumLengthEncoding(["time", "me", "bell"]) == 10
    assert s.minimumLengthEncoding(["t"]) == 2
    rng = random.Random(820)
    for _ in range(200):
        words = [
            "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
            for _ in range(rng.randint(1, 8))
        ]
        uniq = set(words)
        exp = sum(
            len(w) + 1 for w in uniq
            if not any(o != w and o.endswith(w) for o in uniq)
        )
        assert s.minimumLengthEncoding(list(words)) == exp


def test_821():
    s = _sol("821-shortest-distance-to-a-character", "shortest-distance-to-a-character")
    assert s.shortestToChar("loveleetcode", "e") == [3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0]
    assert s.shortestToChar("aaab", "b") == [3, 2, 1, 0]
    rng = random.Random(821)
    for _ in range(200):
        st = "".join(rng.choice("ab") for _ in range(rng.randint(1, 12)))
        if "a" not in st:
            continue
        exp = [min(abs(i - j) for j, ch in enumerate(st) if ch == "a") for i in range(len(st))]
        assert s.shortestToChar(st, "a") == exp


def test_822():
    s = _sol("822-card-flipping-game", "card-flipping-game")
    assert s.flipgame([1, 2, 4, 4, 7], [1, 3, 4, 1, 3]) == 2
    assert s.flipgame([1], [1]) == 0
    rng = random.Random(822)
    for _ in range(200):
        n = rng.randint(1, 6)
        f = [rng.randint(1, 6) for _ in range(n)]
        b = [rng.randint(1, 6) for _ in range(n)]
        best = 0
        for mask in range(1 << n):
            up = {b[i] if mask >> i & 1 else f[i] for i in range(n)}
            down = {f[i] if mask >> i & 1 else b[i] for i in range(n)}
            good = down - up
            if good and (best == 0 or min(good) < best):
                best = min(good)
        assert s.flipgame(f, b) == best


def test_823():
    s = _sol("823-binary-trees-with-factors", "binary-trees-with-factors")
    assert s.numFactoredBinaryTrees([2, 4]) == 3
    assert s.numFactoredBinaryTrees([2, 4, 5, 10]) == 7
    rng = random.Random(823)

    def brute(arr, root):
        total = 1
        for a in arr:
            if root % a == 0 and root // a in arr:
                total += brute(arr, a) * brute(arr, root // a)
        return total

    for _ in range(100):
        arr = rng.sample(range(2, 40), rng.randint(1, 8))
        exp = sum(brute(set(arr), r) for r in arr) % (10**9 + 7)
        assert s.numFactoredBinaryTrees(list(arr)) == exp


def test_824():
    s = _sol("824-goat-latin", "goat-latin")
    assert s.toGoatLatin("I speak Goat Latin") == "Imaa peaksmaaa oatGmaaaa atinLmaaaaa"
    assert s.toGoatLatin("The quick brown fox jumped over the lazy dog") == (
        "heTmaa uickqmaaa rownbmaaaa oxfmaaaaa umpedjmaaaaaa "
        "overmaaaaaaa hetmaaaaaaaa azylmaaaaaaaaa ogdmaaaaaaaaaa"
    )
    assert s.toGoatLatin("a") == "amaa"


def test_825():
    s = _sol("825-friends-of-appropriate-ages", "friends-of-appropriate-ages")
    assert s.numFriendRequests([16, 16]) == 2
    assert s.numFriendRequests([16, 17, 18]) == 2
    assert s.numFriendRequests([20, 30, 100, 110, 120]) == 3
    rng = random.Random(825)
    for _ in range(100):
        ages = [rng.randint(1, 120) for _ in range(rng.randint(1, 30))]
        exp = sum(
            1
            for i, x in enumerate(ages)
            for j, y in enumerate(ages)
            if i != j and not (y <= 0.5 * x + 7 or y > x or (y > 100 and x < 100))
        )
        assert s.numFriendRequests(list(ages)) == exp


def test_826():
    s = _sol("826-most-profit-assigning-work", "most-profit-assigning-work")
    assert s.maxProfitAssignment([2, 4, 6, 8, 10], [10, 20, 30, 40, 50], [4, 5, 6, 7]) == 100
    assert s.maxProfitAssignment([85, 47, 57], [24, 66, 99], [40, 25, 25]) == 0
    rng = random.Random(826)
    for _ in range(200):
        n = rng.randint(1, 6)
        d = [rng.randint(1, 10) for _ in range(n)]
        p = [rng.randint(1, 10) for _ in range(n)]
        w = [rng.randint(1, 10) for _ in range(rng.randint(1, 6))]
        exp = sum(max([p[i] for i in range(n) if d[i] <= x], default=0) for x in w)
        assert s.maxProfitAssignment(d, p, w) == exp


def test_827():
    s = _sol("827-making-a-large-island", "making-a-large-island")
    assert s.largestIsland([[1, 0], [0, 1]]) == 3
    assert s.largestIsland([[1, 1], [1, 0]]) == 4
    assert s.largestIsland([[1, 1], [1, 1]]) == 4
    assert s.largestIsland([[0]]) == 1

    def area(g):
        n = len(g)
        seen = set()
        best = 0
        for r in range(n):
            for c in range(n):
                if g[r][c] and (r, c) not in seen:
                    seen.add((r, c))
                    st = [(r, c)]
                    cnt = 0
                    while st:
                        x, y = st.pop()
                        cnt += 1
                        for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                            if 0 <= a < n and 0 <= b < n and g[a][b] and (a, b) not in seen:
                                seen.add((a, b))
                                st.append((a, b))
                    best = max(best, cnt)
        return best

    rng = random.Random(827)
    for _ in range(200):
        n = rng.randint(1, 5)
        g = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
        exp = area(g)
        for r in range(n):
            for c in range(n):
                if g[r][c] == 0:
                    g[r][c] = 1
                    exp = max(exp, area(g))
                    g[r][c] = 0
        assert s.largestIsland([row[:] for row in g]) == exp
