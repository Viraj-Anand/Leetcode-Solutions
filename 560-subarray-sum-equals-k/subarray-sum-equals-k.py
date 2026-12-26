class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Prefix sums + hashmap of how often each prefix has occurred: O(n).
        seen = {0: 1}
        total = res = 0
        for num in nums:
            total += num
            res += seen.get(total - k, 0)
            seen[total] = seen.get(total, 0) + 1
        return res
