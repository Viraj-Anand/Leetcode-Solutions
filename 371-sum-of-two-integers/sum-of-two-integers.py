class Solution:
    def getSum(self, a: int, b: int) -> int:
        # XOR adds without carry; AND << 1 is the carry. Mask to 32 bits to emulate fixed-width ints.
        mask = 0xFFFFFFFF
        while b & mask:
            a, b = (a ^ b) & mask, ((a & b) << 1) & mask
        # b == 0 under the mask: a is the answer, reinterpreted as signed 32-bit
        a &= mask
        return a if a <= 0x7FFFFFFF else ~(a ^ mask)
