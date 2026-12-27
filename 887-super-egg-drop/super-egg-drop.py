class Solution:
    def superEggDrop(self, k: int, n: int) -> int:
        # dp[j] = max number of floors that can be resolved with j eggs in the current number of moves
        dp = [0] * (k + 1)
        moves = 0
        while dp[k] < n:
            moves += 1
            for j in range(k, 0, -1):
                # drop an egg: it breaks (dp[j-1] floors below) or survives (dp[j] floors above), plus this floor
                dp[j] = dp[j] + dp[j - 1] + 1
        return moves
