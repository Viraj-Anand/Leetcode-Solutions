class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        num &= 0xFFFFFFFF  # two's complement for negatives
        digits = "0123456789abcdef"
        out = []
        while num:
            out.append(digits[num & 15])
            num >>= 4
        return "".join(reversed(out))
