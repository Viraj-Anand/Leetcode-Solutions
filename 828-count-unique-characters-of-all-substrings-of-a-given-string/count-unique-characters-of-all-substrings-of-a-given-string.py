class Solution:
    def uniqueLetterString(self, s: str) -> int:
        n = len(s)
        prev = {}
        nxt = [n] * n
        left = [-1] * n
        for i, ch in enumerate(s):
            left[i] = prev.get(ch, -1)
            if left[i] >= 0:
                nxt[left[i]] = i
            prev[ch] = i
        return sum((i - left[i]) * (nxt[i] - i) for i in range(n))
