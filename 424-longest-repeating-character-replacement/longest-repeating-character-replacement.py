class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Sliding window: a window is valid while (length - count of its most frequent letter) <= k.
        # Recomputing the max over 26 letters keeps it simple and O(26 * n).
        counts = {}
        left = best = 0
        for right, ch in enumerate(s):
            counts[ch] = counts.get(ch, 0) + 1
            while (right - left + 1) - max(counts.values()) > k:
                counts[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
