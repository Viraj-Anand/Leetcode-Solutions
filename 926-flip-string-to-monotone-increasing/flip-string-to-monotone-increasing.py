class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        ones = 0   # ones seen so far
        flips = 0  # min flips so the prefix is monotone increasing
        for ch in s:
            if ch == "1":
                ones += 1
            else:
                flips = min(flips + 1, ones)
        return flips
