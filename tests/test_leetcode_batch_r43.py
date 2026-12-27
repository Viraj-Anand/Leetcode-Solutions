import random
from collections import Counter

from helpers import load_solution


def _p(folder):
    return f"{folder}/{folder.split('-', 1)[1]}.py"


def test_sort_characters_by_frequency():
    s = load_solution(_p("451-sort-characters-by-frequency"))
    assert s.frequencySort("tree") in ("eert", "eetr")
    assert s.frequencySort("cccaaa") in ("cccaaa", "aaaccc")
    assert s.frequencySort("Aabb") in ("bbAa", "bbaA")
    rng = random.Random(1)
    for _ in range(200):
        t = "".join(rng.choice("abcAB12") for _ in range(rng.randint(1, 30)))
        out = s.frequencySort(t)
        assert Counter(out) == Counter(t)
        counts = [Counter(out)[c] for c in dict.fromkeys(out)]
        assert counts == sorted(counts, reverse=True)


def test_assign_cookies():
    s = load_solution(_p("455-assign-cookies"))
    assert s.findContentChildren([1, 2, 3], [1, 1]) == 1
    assert s.findContentChildren([1, 2], [1, 2, 3]) == 2
    assert s.findContentChildren([], [1]) == 0
    assert s.findContentChildren([1], []) == 0
    rng = random.Random(2)
    for _ in range(200):
        g = [rng.randint(1, 6) for _ in range(rng.randint(0, 7))]
        c = [rng.randint(1, 6) for _ in range(rng.randint(0, 7))]
        # brute force: largest k such that k smallest children fit the k largest cookies
        best = 0
        for k in range(min(len(g), len(c)) + 1):
            gs, cs = sorted(g)[:k], sorted(c)[len(c) - k:]
            if all(a <= b for a, b in zip(gs, cs)):
                best = k
        assert s.findContentChildren(list(g), list(c)) == best


def test_132_pattern():
    s = load_solution(_p("456-132-pattern"))
    assert s.find132pattern([1, 2, 3, 4]) is False
    assert s.find132pattern([3, 1, 4, 2]) is True
    assert s.find132pattern([-1, 3, 2, 0]) is True
    assert s.find132pattern([1]) is False
    rng = random.Random(3)
    for _ in range(300):
        a = [rng.randint(-6, 6) for _ in range(rng.randint(1, 9))]
        n = len(a)
        exp = any(a[i] < a[k] < a[j] for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n))
        assert s.find132pattern(a) is exp


def _loop_brute(nums):
    n = len(nums)
    for start in range(n):
        seen = {}
        i, step = start, 0
        fwd = nums[start] > 0
        while i not in seen:
            if (nums[i] > 0) != fwd:
                break
            seen[i] = step
            j = (i + nums[i]) % n
            step += 1
            if j == i:
                break
            i = j
        else:
            if step - seen[i] > 1:
                return True
    return False


def test_circular_array_loop():
    s = load_solution(_p("457-circular-array-loop"))
    assert s.circularArrayLoop([2, -1, 1, 2, 2]) is True
    assert s.circularArrayLoop([-1, -2, -3, -4, -5, 6]) is False
    assert s.circularArrayLoop([1, -1, 5, 1, 4]) is True
    assert s.circularArrayLoop([1]) is False
    rng = random.Random(4)
    for _ in range(500):
        a = [rng.choice([-1, 1]) * rng.randint(1, 6) for _ in range(rng.randint(1, 8))]
        assert s.circularArrayLoop(list(a)) is _loop_brute(a), a


def test_poor_pigs():
    s = load_solution(_p("458-poor-pigs"))
    assert s.poorPigs(4, 15, 15) == 2
    assert s.poorPigs(4, 15, 30) == 2
    assert s.poorPigs(1, 1, 1) == 0
    assert s.poorPigs(1000, 1, 1) == 10
    assert s.poorPigs(125, 1, 4) == 3


def test_repeated_substring_pattern():
    s = load_solution(_p("459-repeated-substring-pattern"))
    assert s.repeatedSubstringPattern("abab") is True
    assert s.repeatedSubstringPattern("aba") is False
    assert s.repeatedSubstringPattern("abcabcabcabc") is True
    assert s.repeatedSubstringPattern("a") is False
    rng = random.Random(5)
    for _ in range(500):
        t = "".join(rng.choice("ab") for _ in range(rng.randint(1, 12)))
        exp = any(len(t) % k == 0 and t[:k] * (len(t) // k) == t for k in range(1, len(t)))
        assert s.repeatedSubstringPattern(t) is exp


def test_lfu_cache():
    c = load_solution(_p("460-lfu-cache"), 2, class_name="LFUCache")
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1
    assert c.get(3) == 3
    c.put(4, 4)
    assert c.get(1) == -1
    assert c.get(3) == 3
    assert c.get(4) == 4
    z = load_solution(_p("460-lfu-cache"), 0, class_name="LFUCache")
    z.put(0, 0)
    assert z.get(0) == -1


def test_lfu_cache_random_vs_reference():
    rng = random.Random(6)
    for _ in range(100):
        cap = rng.randint(0, 3)
        c = load_solution(_p("460-lfu-cache"), cap, class_name="LFUCache")
        data = {}  # key -> [value, freq, last_used]
        clock = 0
        for _ in range(60):
            clock += 1
            k = rng.randint(0, 4)
            if rng.random() < 0.5:
                exp = -1
                if k in data:
                    data[k][1] += 1
                    data[k][2] = clock
                    exp = data[k][0]
                assert c.get(k) == exp
            else:
                v = rng.randint(0, 99)
                c.put(k, v)
                if cap == 0:
                    continue
                if k in data:
                    data[k] = [v, data[k][1] + 1, clock]
                else:
                    if len(data) >= cap:
                        victim = min(data, key=lambda x: (data[x][1], data[x][2]))
                        del data[victim]
                    data[k] = [v, 1, clock]


def test_hamming_distance():
    s = load_solution(_p("461-hamming-distance"))
    assert s.hammingDistance(1, 4) == 2
    assert s.hammingDistance(3, 1) == 1
    assert s.hammingDistance(0, 0) == 0
    assert s.hammingDistance(0, 2**31 - 1) == 31
    rng = random.Random(7)
    for _ in range(200):
        x, y = rng.randint(0, 2**31 - 1), rng.randint(0, 2**31 - 1)
        assert s.hammingDistance(x, y) == bin(x ^ y).count("1")
