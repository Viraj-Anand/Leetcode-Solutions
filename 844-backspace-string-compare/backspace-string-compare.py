class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def skip(string, i):
            """Index of the next surviving character at or before i (or -1)."""
            back = 0
            while i >= 0:
                if string[i] == "#":
                    back += 1
                elif back:
                    back -= 1
                else:
                    break
                i -= 1
            return i

        i, j = len(s) - 1, len(t) - 1
        while True:
            i, j = skip(s, i), skip(t, j)
            if i < 0 or j < 0:
                return i < 0 and j < 0
            if s[i] != t[j]:
                return False
            i -= 1
            j -= 1
