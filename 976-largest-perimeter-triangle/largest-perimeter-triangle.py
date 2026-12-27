class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        # In descending order, the first consecutive triple that satisfies the
        # triangle inequality has the largest perimeter.
        nums = sorted(nums, reverse=True)
        for i in range(len(nums) - 2):
            if nums[i] < nums[i + 1] + nums[i + 2]:
                return nums[i] + nums[i + 1] + nums[i + 2]
        return 0
