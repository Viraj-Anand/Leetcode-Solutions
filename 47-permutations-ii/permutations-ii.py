from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # Sort so equal values are adjacent, then skip a duplicate unless its
        # left twin is already in the path (keeps one canonical order).
        nums = sorted(nums)
        res = []
        used = [False] * len(nums)
        path = []

        def dfs() -> None:
            if len(path) == len(nums):
                res.append(path[:])
                return
            for i, num in enumerate(nums):
                if used[i]:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(num)
                dfs()
                path.pop()
                used[i] = False

        dfs()
        return res
