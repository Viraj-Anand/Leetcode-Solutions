class Solution:
    def distinctSubseqII(self, s: str) -> int:
        mod = 10**9 + 7
        ends = {}  # char -> number of distinct subsequences ending with it
        total = 0
        for ch in s:
            new = (total + 1) % mod  # extend every subsequence so far, plus ch alone
            total = (total + new - ends.get(ch, 0)) % mod
            ends[ch] = new
        return total
