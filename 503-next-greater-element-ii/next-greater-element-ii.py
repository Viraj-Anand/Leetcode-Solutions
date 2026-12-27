from typing import List


class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        # Monotonic stack of indices still waiting for a greater value.
        # Walking the array twice simulates the circular wrap-around: O(n).
        n = len(nums)
        res = [-1] * n
        stack = []
        for i in range(2 * n):
            x = nums[i % n]
            while stack and nums[stack[-1]] < x:
                res[stack.pop()] = x
            if i < n:
                stack.append(i)
        return res
