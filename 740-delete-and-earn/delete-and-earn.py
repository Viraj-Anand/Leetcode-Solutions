from collections import Counter


class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        cnt = Counter(nums)
        take = skip = 0
        prev = None
        for v in sorted(cnt):
            gain = v * cnt[v]
            if prev is not None and prev + 1 == v:
                take, skip = skip + gain, max(take, skip)
            else:
                take, skip = max(take, skip) + gain, max(take, skip)
            prev = v
        return max(take, skip)
