class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        best = 0
        for uniq in range(1, len(set(s)) + 1):
            # window with exactly `uniq` distinct characters
            cnt = {}
            lo = ok = 0
            for hi, ch in enumerate(s):
                cnt[ch] = cnt.get(ch, 0) + 1
                if cnt[ch] == k:
                    ok += 1
                while len(cnt) > uniq:
                    c = s[lo]
                    if cnt[c] == k:
                        ok -= 1
                    cnt[c] -= 1
                    if cnt[c] == 0:
                        del cnt[c]
                    lo += 1
                if len(cnt) == uniq and ok == uniq:
                    best = max(best, hi - lo + 1)
        return best
