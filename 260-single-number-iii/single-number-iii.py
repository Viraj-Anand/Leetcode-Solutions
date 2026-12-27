class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        xor = 0
        for n in nums:
            xor ^= n  # a ^ b, since every pair cancels
        low = xor & -xor  # a bit where a and b differ
        a = 0
        for n in nums:
            if n & low:
                a ^= n
        return [a, xor ^ a]
