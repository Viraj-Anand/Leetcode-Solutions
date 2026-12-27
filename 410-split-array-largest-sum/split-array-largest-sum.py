class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        # Binary search on the answer: smallest cap such that greedy needs <= k pieces.
        lo, hi = max(nums), sum(nums)
        while lo < hi:
            cap = (lo + hi) // 2
            pieces, cur = 1, 0
            for n in nums:
                if cur + n > cap:
                    pieces += 1
                    cur = 0
                cur += n
            if pieces <= k:
                hi = cap
            else:
                lo = cap + 1
        return lo
