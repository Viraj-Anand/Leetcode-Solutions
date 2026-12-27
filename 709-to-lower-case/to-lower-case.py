class Solution:
    def toLowerCase(self, s: str) -> str:
        # only ASCII 'A'-'Z' changes; set bit 5 (+32) on those
        return "".join(chr(ord(c) + 32) if "A" <= c <= "Z" else c for c in s)
