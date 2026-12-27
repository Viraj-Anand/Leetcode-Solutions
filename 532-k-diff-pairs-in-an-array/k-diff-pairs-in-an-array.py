from collections import Counter


class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        if k < 0:
            return 0
        cnt = Counter(nums)
        if k == 0:
            return sum(1 for c in cnt.values() if c > 1)
        return sum(1 for x in cnt if x + k in cnt)
