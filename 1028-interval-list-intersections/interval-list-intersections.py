from typing import List


class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        m = len(firstList)
        n = len(secondList)
        i = 0
        j = 0
        res = []
        while i < m and j < n:
            start = max(firstList[i][0], secondList[j][0])  # later of the two starts
            end = min(firstList[i][1], secondList[j][1])    # earlier of the two ends

            if start <= end:  # overlapping, so record the intersection
                res.append([start, end])

            # Advance whichever interval ends first; it cannot intersect anything later.
            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1

        return res
