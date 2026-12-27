class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        best = run = 0
        for n in nums:
            run = run + 1 if n == 1 else 0
            best = max(best, run)
        return best
