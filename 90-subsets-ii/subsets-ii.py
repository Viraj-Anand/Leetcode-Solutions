class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # Sort, then skip an equal value at the same depth so each multiset appears once.
        nums = sorted(nums)
        res, path = [], []

        def go(start):
            res.append(path[:])
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                go(i + 1)
                path.pop()

        go(0)
        return res
