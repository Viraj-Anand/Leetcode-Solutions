class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        # Split stones into two groups with sums as close as possible (subset sum).
        total = sum(stones)
        reachable = 1  # bitset of achievable subset sums
        for s in stones:
            reachable |= reachable << s
        for half in range(total // 2, -1, -1):
            if reachable >> half & 1:
                return total - 2 * half
        return total
