class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        longest = [0] * 26  # longest valid run ending in each letter
        run = 0
        for i, ch in enumerate(s):
            if i and (ord(ch) - ord(s[i - 1])) % 26 == 1:
                run += 1
            else:
                run = 1
            k = ord(ch) - 97
            if run > longest[k]:
                longest[k] = run
        return sum(longest)
