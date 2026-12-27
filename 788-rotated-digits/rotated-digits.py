class Solution:
    def rotatedDigits(self, n: int) -> int:
        same = set("018")
        diff = set("2569")
        valid = same | diff
        count = 0
        for x in range(1, n + 1):
            s = set(str(x))
            if s <= valid and s & diff:
                count += 1
        return count
