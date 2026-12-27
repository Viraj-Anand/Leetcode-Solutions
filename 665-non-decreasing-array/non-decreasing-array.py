class Solution:
    def checkPossibility(self, nums: List[int]) -> bool:
        nums = list(nums)
        changed = False
        for i in range(1, len(nums)):
            if nums[i - 1] > nums[i]:
                if changed:
                    return False
                changed = True
                # Prefer lowering the earlier value; raise the current one only when that is needed.
                if i >= 2 and nums[i - 2] > nums[i]:
                    nums[i] = nums[i - 1]
                else:
                    nums[i - 1] = nums[i]
        return True
