from typing import List


class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        seen = set()
        dup = 0
        for x in nums:
            if x in seen:
                dup = x
            seen.add(x)
        # sum(1..n) - (sum(nums) - dup) is the missing number
        missing = n * (n + 1) // 2 - (sum(nums) - dup)
        return [dup, missing]
