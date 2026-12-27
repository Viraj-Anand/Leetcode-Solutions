class Solution:
    def magicalString(self, n: int) -> int:
        if n <= 0:
            return 0
        s = [1, 2, 2]
        i = 2  # s[i] is the next group length
        while len(s) < n:
            nxt = 3 - s[-1]  # groups alternate between 1 and 2
            s.extend([nxt] * s[i])
            i += 1
        return s[:n].count(1)
