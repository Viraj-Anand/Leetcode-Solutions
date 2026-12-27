class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        # Two equal prefix sums mod k at indices at least 2 apart give a good subarray.
        first = {0: -1}  # prefix remainder -> earliest prefix index
        rem = 0
        for i, x in enumerate(nums):
            rem = (rem + x) % k
            if rem in first:
                if i - first[rem] >= 2:
                    return True
            else:
                first[rem] = i
        return False
