class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # res[i] = product of everything left of i, then multiply by everything right of i.
        n = len(nums)
        res = [1] * n
        left = 1
        for i in range(n):
            res[i] = left
            left *= nums[i]
        right = 1
        for i in range(n - 1, -1, -1):
            res[i] *= right
            right *= nums[i]
        return res
