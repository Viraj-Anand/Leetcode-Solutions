class Solution:
    def smallestRangeII(self, nums: List[int], k: int) -> int:
        a = sorted(nums)
        best = a[-1] - a[0]
        for i in range(len(a) - 1):
            hi = max(a[-1] - k, a[i] + k)
            lo = min(a[0] + k, a[i + 1] - k)
            best = min(best, hi - lo)
        return best
