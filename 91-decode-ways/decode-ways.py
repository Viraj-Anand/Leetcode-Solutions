class Solution:
    def numDecodings(self, s: str) -> int:
        # dp over prefixes, keeping only the last two counts.
        prev2, prev1 = 1, 1  # ways for prefix length i-2 and i-1 (empty prefix has 1 way)
        if s[0] == "0":
            return 0
        for i in range(1, len(s)):
            cur = 0
            if s[i] != "0":
                cur += prev1
            if 10 <= int(s[i - 1:i + 1]) <= 26:
                cur += prev2
            prev2, prev1 = prev1, cur
        return prev1
