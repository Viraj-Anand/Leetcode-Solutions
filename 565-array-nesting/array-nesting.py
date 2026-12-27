class Solution:
    def arrayNesting(self, nums: List[int]) -> int:
        # The permutation splits into cycles; the answer is the longest cycle.
        seen = [False] * len(nums)
        best = 0
        for i in range(len(nums)):
            length = 0
            while not seen[i]:
                seen[i] = True
                i = nums[i]
                length += 1
            best = max(best, length)
        return best
