from typing import List


class Solution:
    def minSwap(self, nums1: List[int], nums2: List[int]) -> int:
        keep, swap = 0, 1  # min swaps up to index i without / with swapping position i
        for i in range(1, len(nums1)):
            a, b = nums1[i - 1], nums2[i - 1]
            c, d = nums1[i], nums2[i]
            new_keep = new_swap = float("inf")
            if a < c and b < d:
                new_keep = min(new_keep, keep)
                new_swap = min(new_swap, swap + 1)
            if a < d and b < c:
                new_keep = min(new_keep, swap)
                new_swap = min(new_swap, keep + 1)
            keep, swap = new_keep, new_swap
        return min(keep, swap)
