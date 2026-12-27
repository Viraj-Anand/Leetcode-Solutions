from itertools import zip_longest


class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        a = version1.split(".")
        b = version2.split(".")
        for x, y in zip_longest(a, b, fillvalue="0"):
            x, y = int(x), int(y)
            if x != y:
                return -1 if x < y else 1
        return 0
