class Solution:
    def partitionDisjoint(self, nums: List[int]) -> int:
        left_max = cur_max = nums[0]
        pos = 1
        for i in range(1, len(nums)):
            cur_max = max(cur_max, nums[i])
            if nums[i] < left_max:
                left_max = cur_max
                pos = i + 1
        return pos
