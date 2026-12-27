class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        # Treat 0 as -1; a balanced subarray is one whose prefix sums repeat.
        first = {0: -1}
        total = best = 0
        for i, x in enumerate(nums):
            total += 1 if x else -1
            if total in first:
                best = max(best, i - first[total])
            else:
                first[total] = i
        return best
