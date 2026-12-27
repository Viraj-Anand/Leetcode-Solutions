class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        # After sorting, pairing neighbours wastes the least: take every even index.
        return sum(sorted(nums)[::2])
