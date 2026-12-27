from typing import List


class Solution:
    def advantageCount(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Greedy: walk nums1 in sorted order; each value either beats the
        # smallest unassigned nums2 value or is sacrificed against the largest.
        order = sorted(range(len(nums2)), key=nums2.__getitem__)
        lo, hi = 0, len(nums2) - 1
        res = [0] * len(nums2)
        for x in sorted(nums1):
            if x > nums2[order[lo]]:
                res[order[lo]] = x
                lo += 1
            else:
                res[order[hi]] = x
                hi -= 1
        return res
