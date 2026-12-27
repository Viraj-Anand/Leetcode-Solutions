from typing import List


class Solution:
    def largestDivisibleSubset(self, nums: List[int]) -> List[int]:
        if not nums:
            return []
        nums = sorted(nums)
        n = len(nums)
        size = [1] * n    # size of best chain ending at i
        prev = [-1] * n   # previous element in that chain
        for i in range(n):
            for j in range(i):
                if nums[i] % nums[j] == 0 and size[j] + 1 > size[i]:
                    size[i] = size[j] + 1
                    prev[i] = j
        i = max(range(n), key=size.__getitem__)
        out = []
        while i != -1:
            out.append(nums[i])
            i = prev[i]
        return out[::-1]
