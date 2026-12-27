from typing import List


class Solution:
    def reversePairs(self, nums: List[int]) -> int:
        def sort(a):
            if len(a) <= 1:
                return a, 0
            mid = len(a) // 2
            left, cl = sort(a[:mid])
            right, cr = sort(a[mid:])
            count = cl + cr
            j = 0
            for x in left:  # both halves sorted: j only moves forward
                while j < len(right) and x > 2 * right[j]:
                    j += 1
                count += j
            merged, i, j = [], 0, 0
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    merged.append(left[i]); i += 1
                else:
                    merged.append(right[j]); j += 1
            merged += left[i:] + right[j:]
            return merged, count

        return sort(nums)[1]
