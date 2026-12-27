from typing import List


class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        end = 0  # furthest index reachable with `jumps` jumps
        far = 0  # furthest index reachable with `jumps + 1` jumps
        for i in range(len(nums) - 1):
            far = max(far, i + nums[i])
            if i == end:
                jumps += 1
                end = far
        return jumps
