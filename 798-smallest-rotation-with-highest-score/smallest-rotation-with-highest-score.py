from typing import List


class Solution:
    def bestRotation(self, nums: List[int]) -> int:
        n = len(nums)
        # diff[k] = change in score when going from rotation k-1 to k
        diff = [0] * (n + 1)
        for i, v in enumerate(nums):
            # element at index i scores for rotations k where (i - k) % n >= v
            # it scores while its new index is in [v, n-1]; that is k in [i+1, i-v+n] (mod n)
            lo = (i + 1) % n
            hi = (i - v + n) % n
            diff[lo] += 1
            diff[hi + 1] -= 1
            if lo > hi:  # the interval wraps around
                diff[0] += 1
                diff[n] -= 1
        best, best_k, score = -1, 0, 0
        for k in range(n):
            score += diff[k]
            if score > best:
                best, best_k = score, k
        return best_k
