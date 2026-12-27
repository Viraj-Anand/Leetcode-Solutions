import random

from helpers import TreeNode, build_tree, load_solution, tree_to_list


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_repeated_string_match():
    s = _sol("686-repeated-string-match", "repeated-string-match")
    assert s.repeatedStringMatch("abcd", "cdabcdab") == 3
    assert s.repeatedStringMatch("a", "aa") == 2
    assert s.repeatedStringMatch("a", "a") == 1
    assert s.repeatedStringMatch("abc", "wxyz") == -1
    assert s.repeatedStringMatch("abc", "cabcabca") == 4
    assert s.repeatedStringMatch("abcd", "abcdabcd") == 2
    assert s.repeatedStringMatch("ab", "c") == -1
    rng = random.Random(3)
    for _ in range(300):
        a = "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
        b = "".join(rng.choice("ab") for _ in range(rng.randint(1, 12)))
        want = next((t for t in range(1, 15) if b in a * t), -1)
        assert s.repeatedStringMatch(a, b) == want


def test_longest_univalue_path():
    s = _sol("687-longest-univalue-path", "longest-univalue-path")
    assert s.longestUnivaluePath(build_tree([5, 4, 5, 1, 1, None, 5])) == 2
    assert s.longestUnivaluePath(build_tree([1, 4, 5, 4, 4, None, 5])) == 2
    assert s.longestUnivaluePath(None) == 0
    assert s.longestUnivaluePath(build_tree([7])) == 0
    assert s.longestUnivaluePath(build_tree([1, 1, 1, 1, 1, 1, 1])) == 4
    # deep same-value chain must not hit the recursion limit
    root = cur = TreeNode(1)
    for _ in range(5000):
        cur.left = TreeNode(1)
        cur = cur.left
    assert s.longestUnivaluePath(root) == 5000


class Employee:
    def __init__(self, id, importance, subordinates):
        self.id = id
        self.importance = importance
        self.subordinates = subordinates


def test_employee_importance():
    s = _sol("690-employee-importance", "employee-importance")
    emps = [Employee(1, 5, [2, 3]), Employee(2, 3, []), Employee(3, 3, [])]
    assert s.getImportance(emps, 1) == 11
    assert s.getImportance(emps, 2) == 3
    assert s.getImportance([Employee(1, 2, [5]), Employee(5, -3, [])], 5) == -3
    assert s.getImportance([Employee(1, 2, [5]), Employee(5, -3, [])], 1) == -1
    chain = [Employee(i, 1, [i + 1]) for i in range(1, 2000)] + [Employee(2000, 1, [])]
    assert s.getImportance(chain, 1) == 2000


def test_top_k_frequent_words():
    s = _sol("692-top-k-frequent-words", "top-k-frequent-words")
    assert s.topKFrequent(["i", "love", "leetcode", "i", "love", "coding"], 2) == ["i", "love"]
    words = ["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"]
    assert s.topKFrequent(words, 4) == ["the", "is", "sunny", "day"]
    assert s.topKFrequent(["b", "a"], 2) == ["a", "b"]
    assert s.topKFrequent(["x"], 1) == ["x"]
    rng = random.Random(4)
    for _ in range(100):
        ws = [rng.choice("abcdefg") for _ in range(rng.randint(1, 30))]
        uniq = sorted(set(ws), key=lambda w: (-ws.count(w), w))
        k = rng.randint(1, len(uniq))
        assert s.topKFrequent(ws, k) == uniq[:k]


def test_binary_number_with_alternating_bits():
    s = _sol("693-binary-number-with-alternating-bits", "binary-number-with-alternating-bits")
    assert s.hasAlternatingBits(5) is True
    assert s.hasAlternatingBits(7) is False
    assert s.hasAlternatingBits(11) is False
    assert s.hasAlternatingBits(1) is True
    assert s.hasAlternatingBits(2) is True
    assert s.hasAlternatingBits(2 ** 31 - 1) is False
    for n in range(1, 2000):
        b = bin(n)[2:]
        assert s.hasAlternatingBits(n) is ("00" not in b and "11" not in b)


def test_partition_to_k_equal_sum_subsets():
    s = _sol("698-partition-to-k-equal-sum-subsets", "partition-to-k-equal-sum-subsets")
    assert s.canPartitionKSubsets([4, 3, 2, 3, 5, 2, 1], 4) is True
    assert s.canPartitionKSubsets([1, 2, 3, 4], 3) is False
    assert s.canPartitionKSubsets([1], 1) is True
    assert s.canPartitionKSubsets([2, 2, 2, 2, 3, 4, 5], 4) is False
    assert s.canPartitionKSubsets([10, 10, 10, 7, 7, 7, 7, 7, 7, 6, 6, 6], 3) is True
    assert s.canPartitionKSubsets([1] * 16, 16) is True

    def ref(nums, k):
        total = sum(nums)
        if total % k:
            return False
        t = total // k
        buckets = [0] * k

        def go(i):
            if i == len(nums):
                return all(b == t for b in buckets)
            for j in range(k):
                if buckets[j] + nums[i] <= t:
                    buckets[j] += nums[i]
                    if go(i + 1):
                        buckets[j] -= nums[i]
                        return True
                    buckets[j] -= nums[i]
            return False

        return go(0)

    rng = random.Random(5)
    for _ in range(200):
        nums = [rng.randint(1, 6) for _ in range(rng.randint(1, 8))]
        k = rng.randint(1, len(nums))
        assert s.canPartitionKSubsets(nums, k) is ref(nums, k)


def test_falling_squares():
    s = _sol("699-falling-squares", "falling-squares")
    assert s.fallingSquares([[1, 2], [2, 3], [6, 1]]) == [2, 5, 5]
    assert s.fallingSquares([[100, 100], [200, 100]]) == [100, 100]
    assert s.fallingSquares([[1, 1], [2, 1]]) == [1, 1]  # touching sides do not stack
    assert s.fallingSquares([[1, 2], [1, 2], [1, 2]]) == [2, 4, 6]
    assert s.fallingSquares([[9, 7], [1, 9], [3, 1]]) == [7, 16, 17]
    assert s.fallingSquares([[4, 1]]) == [4 and 1]


def test_insert_into_a_binary_search_tree():
    s = _sol("701-insert-into-a-binary-search-tree", "insert-into-a-binary-search-tree")
    assert tree_to_list(s.insertIntoBST(build_tree([4, 2, 7, 1, 3]), 5)) == [4, 2, 7, 1, 3, 5]
    assert tree_to_list(s.insertIntoBST(build_tree([40, 20, 60, 10, 30, 50, 70]), 25)) == [40, 20, 60, 10, 30, 50, 70, None, None, 25]
    assert tree_to_list(s.insertIntoBST(None, 5)) == [5]
    assert tree_to_list(s.insertIntoBST(build_tree([5]), 1)) == [5, 1]

    def inorder(n):
        out, st = [], []
        while st or n:
            while n:
                st.append(n)
                n = n.left
            n = st.pop()
            out.append(n.val)
            n = n.right
        return out

    rng = random.Random(6)
    vals = rng.sample(range(-500, 500), 200)
    root = None
    for v in vals:
        root = s.insertIntoBST(root, v)
    assert inorder(root) == sorted(vals)
    # degenerate ascending insertions must not hit the recursion limit
    root = None
    for v in range(3000):
        root = s.insertIntoBST(root, v)
    assert root.val == 0
