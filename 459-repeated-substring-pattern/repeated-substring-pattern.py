class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        # KMP failure table: s is periodic iff the shortest period p = n - fail[-1] divides n and p < n. O(n).
        n = len(s)
        fail = [0] * n
        k = 0
        for i in range(1, n):
            while k and s[i] != s[k]:
                k = fail[k - 1]
            if s[i] == s[k]:
                k += 1
            fail[i] = k
        period = n - fail[-1]
        return fail[-1] > 0 and n % period == 0
