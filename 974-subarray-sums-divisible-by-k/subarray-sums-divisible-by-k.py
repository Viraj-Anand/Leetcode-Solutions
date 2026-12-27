from collections import defaultdict


class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        # Two prefix sums with equal remainder bound a subarray divisible by k.
        seen = defaultdict(int)
        seen[0] = 1
        prefix = count = 0
        for n in nums:
            prefix = (prefix + n) % k
            count += seen[prefix]
            seen[prefix] += 1
        return count
