from typing import List


class Solution:
    def sumEvenAfterQueries(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        even_sum = sum(x for x in nums if x % 2 == 0)
        res = []
        for val, idx in queries:
            if nums[idx] % 2 == 0:
                even_sum -= nums[idx]  # old value leaves the even sum
            nums[idx] += val
            if nums[idx] % 2 == 0:
                even_sum += nums[idx]  # new value joins it
            res.append(even_sum)
        return res
