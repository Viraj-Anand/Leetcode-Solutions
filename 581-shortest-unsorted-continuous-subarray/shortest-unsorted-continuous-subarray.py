class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        # Right end: last index smaller than the running max from the left.
        # Left end: first index larger than the running min from the right.
        n = len(nums)
        start, end = 0, -1
        hi, lo = nums[0], nums[-1]
        for i in range(n):
            hi = max(hi, nums[i])
            if nums[i] < hi:
                end = i
            lo = min(lo, nums[n - 1 - i])
            if nums[n - 1 - i] > lo:
                start = n - 1 - i
        return end - start + 1
