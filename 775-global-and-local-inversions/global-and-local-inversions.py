from typing import List


class Solution:
    def isIdealPermutation(self, nums: List[int]) -> bool:
        # every local inversion is global, so counts match iff no element
        # is more than one position away from its sorted place
        return all(abs(v - i) <= 1 for i, v in enumerate(nums))
