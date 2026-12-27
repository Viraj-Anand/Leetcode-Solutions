from typing import List


class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []

        def dfs(start):
            if len(path) >= 2:
                res.append(path[:])
            used = set()  # skip equal values at the same depth to avoid duplicates
            for i in range(start, len(nums)):
                x = nums[i]
                if x in used or (path and x < path[-1]):
                    continue
                used.add(x)
                path.append(x)
                dfs(i + 1)
                path.pop()

        dfs(0)
        return res
