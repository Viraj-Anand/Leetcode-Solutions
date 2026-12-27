from typing import List


class Solution:
    def longestMountain(self, arr: List[int]) -> int:
        n = len(arr)
        best = 0
        i = 0
        while i < n - 1:
            # i is the candidate left foot; walk up, then down.
            j = i
            while j + 1 < n and arr[j] < arr[j + 1]:
                j += 1
            peak = j
            while j + 1 < n and arr[j] > arr[j + 1]:
                j += 1
            if peak > i and j > peak:
                best = max(best, j - i + 1)
            i = j if j > i else i + 1
        return best
