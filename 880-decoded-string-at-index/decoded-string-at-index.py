class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        # length of the full decoded string (never materialised)
        size = 0
        for c in s:
            size = size * int(c) if c.isdigit() else size + 1
        # walk backwards, undoing each step while shrinking k
        for c in reversed(s):
            k %= size
            if k == 0 and c.isalpha():
                return c
            size = size // int(c) if c.isdigit() else size - 1
        return ""
