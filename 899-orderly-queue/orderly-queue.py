class Solution:
    def orderlyQueue(self, s: str, k: int) -> str:
        if k > 1:
            # With k >= 2 any permutation is reachable.
            return "".join(sorted(s))
        # k == 1: only rotations are possible.
        return min(s[i:] + s[:i] for i in range(len(s)))
