class Solution:
    def makeLargestSpecial(self, s: str) -> str:
        parts = []
        balance = start = 0
        for i, ch in enumerate(s):
            balance += 1 if ch == "1" else -1
            if balance == 0:
                parts.append("1" + self.makeLargestSpecial(s[start + 1:i]) + "0")
                start = i + 1
        parts.sort(reverse=True)
        return "".join(parts)
