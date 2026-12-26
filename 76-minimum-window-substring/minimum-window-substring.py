from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Sliding window: grow right until valid, then shrink left. O(m + n).
        if not t or len(t) > len(s):
            return ""
        need = Counter(t)
        missing = len(t)
        best_l, best_len = 0, float("inf")
        l = 0
        for r, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            if missing == 0:
                while need[s[l]] < 0:
                    need[s[l]] += 1
                    l += 1
                if r - l + 1 < best_len:
                    best_l, best_len = l, r - l + 1
                need[s[l]] += 1
                missing += 1
                l += 1
        return "" if best_len == float("inf") else s[best_l:best_l + best_len]
