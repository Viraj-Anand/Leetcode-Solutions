from typing import List


class Solution:
    def largestSumOfAverages(self, nums: List[int], k: int) -> float:
        n = len(nums)
        pre = [0]
        for x in nums:
            pre.append(pre[-1] + x)
        # dp[i] = best score for suffix nums[i:] with the current number of groups
        dp = [(pre[n] - pre[i]) / (n - i) for i in range(n)]
        for _ in range(k - 1):
            for i in range(n):
                for j in range(i + 1, n):
                    dp[i] = max(dp[i], (pre[j] - pre[i]) / (j - i) + dp[j])
        return dp[0]
