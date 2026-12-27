class Solution:
    def findComplement(self, num: int) -> int:
        # flip only the bits up to the highest set bit
        return num ^ ((1 << num.bit_length()) - 1)
