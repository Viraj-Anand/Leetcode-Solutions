class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_needed = 0
        added = 0
        for ch in s:
            if ch == "(":
                open_needed += 1
            elif open_needed:
                open_needed -= 1
            else:
                added += 1
        return added + open_needed
