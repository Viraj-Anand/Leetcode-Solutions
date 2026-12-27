class Solution:
    def binaryGap(self, n: int) -> int:
        best = 0
        last = -1
        for i in range(n.bit_length()):
            if n >> i & 1:
                if last >= 0:
                    best = max(best, i - last)
                last = i
        return best
