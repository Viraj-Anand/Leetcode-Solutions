from typing import List


class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        n = len(nums)
        flipped = 0  # parity of flips currently covering index i
        ends = [0] * (n + 1)  # ends[i] = 1 if a flip stops covering at i
        res = 0
        for i in range(n):
            flipped ^= ends[i]
            if nums[i] ^ flipped == 0:  # effective bit is 0, must start a flip here
                if i + k > n:
                    return -1
                res += 1
                flipped ^= 1
                ends[i + k] ^= 1
        return res
