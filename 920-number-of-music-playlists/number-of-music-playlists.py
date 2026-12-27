class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        MOD = 10**9 + 7
        # dp[j] = playlists of the current length that use exactly j distinct songs.
        dp = [0] * (n + 1)
        dp[0] = 1
        for _ in range(goal):
            nxt = [0] * (n + 1)
            for j in range(1, n + 1):
                # play a new song (n - j + 1 unused choices) or replay one outside the last k.
                nxt[j] = (dp[j - 1] * (n - j + 1) + dp[j] * max(j - k, 0)) % MOD
            dp = nxt
        return dp[n]
