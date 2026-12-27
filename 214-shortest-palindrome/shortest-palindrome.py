class Solution:
    def shortestPalindrome(self, s: str) -> str:
        # KMP failure function of s + "#" + reverse(s): its last value is the
        # length of the longest palindromic prefix of s.
        t = s + "#" + s[::-1]
        fail = [0] * len(t)
        for i in range(1, len(t)):
            k = fail[i - 1]
            while k and t[i] != t[k]:
                k = fail[k - 1]
            if t[i] == t[k]:
                k += 1
            fail[i] = k
        return s[fail[-1]:][::-1] + s
