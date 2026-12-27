class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        # Walk the implicit denary trie of 1..n. At each prefix, count how many numbers live in its
        # subtree: if k falls inside, descend; otherwise skip to the next sibling. O(log(n)^2) time.
        def subtree_size(prefix: int) -> int:
            lo, hi, size = prefix, prefix + 1, 0
            while lo <= n:
                size += min(n + 1, hi) - lo
                lo *= 10
                hi *= 10
            return size

        cur = 1
        k -= 1  # cur (= 1) is the first number
        while k > 0:
            size = subtree_size(cur)
            if size <= k:
                k -= size
                cur += 1
            else:
                k -= 1
                cur *= 10
        return cur
