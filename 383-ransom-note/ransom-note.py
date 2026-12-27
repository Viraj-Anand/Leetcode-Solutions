from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        have = Counter(magazine)
        for ch in ransomNote:
            if have[ch] <= 0:
                return False
            have[ch] -= 1
        return True
