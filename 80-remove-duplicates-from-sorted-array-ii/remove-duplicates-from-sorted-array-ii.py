class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Write pointer k: keep nums[i] unless it equals the value two slots behind the write position. O(n), O(1).
        k = 0
        for x in nums:
            if k < 2 or x != nums[k - 2]:
                nums[k] = x
                k += 1
        return k
