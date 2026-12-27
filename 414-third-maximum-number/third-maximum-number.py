from typing import List


class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        top = []  # up to three distinct values, descending
        for x in nums:
            if x in top:
                continue
            top.append(x)
            top.sort(reverse=True)
            if len(top) > 3:
                top.pop()
        return top[2] if len(top) == 3 else top[0]
