from typing import List


class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        # For each value keep (count, first index); the shortest subarray with
        # the degree spans first..last occurrence of a most frequent value.
        count, first = {}, {}
        best_deg = best_len = 0
        for i, x in enumerate(nums):
            first.setdefault(x, i)
            count[x] = count.get(x, 0) + 1
            length = i - first[x] + 1
            if count[x] > best_deg or (count[x] == best_deg and length < best_len):
                best_deg, best_len = count[x], length
        return best_len
