from typing import List


class Solution:
    def optimalDivision(self, nums: List[int]) -> str:
        # Maximise by dividing nums[0] by the smallest possible value of the rest,
        # which is nums[1] / nums[2] / ... evaluated left to right.
        if len(nums) == 1:
            return str(nums[0])
        if len(nums) == 2:
            return f"{nums[0]}/{nums[1]}"
        return f"{nums[0]}/({'/'.join(map(str, nums[1:]))})"
