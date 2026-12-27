class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        out = []
        while columnNumber > 0:
            columnNumber -= 1  # bijective base 26: shift to 0-based
            columnNumber, r = divmod(columnNumber, 26)
            out.append(chr(ord("A") + r))
        return "".join(reversed(out))
