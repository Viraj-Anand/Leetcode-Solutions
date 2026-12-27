from collections import deque


class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        # Monotonic deque of increasing prefix sums.
        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1] + x)
        best = len(nums) + 1
        dq = deque()
        for i, p in enumerate(prefix):
            while dq and p - prefix[dq[0]] >= k:
                best = min(best, i - dq.popleft())
            while dq and prefix[dq[-1]] >= p:
                dq.pop()
            dq.append(i)
        return best if best <= len(nums) else -1
