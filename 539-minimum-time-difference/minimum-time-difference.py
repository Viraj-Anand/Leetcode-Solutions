from typing import List


class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        if len(timePoints) > 1440:  # pigeonhole: only 1440 distinct minutes exist
            return 0
        mins = sorted(int(t[:2]) * 60 + int(t[3:]) for t in timePoints)
        best = mins[0] + 1440 - mins[-1]  # wrap-around gap across midnight
        for a, b in zip(mins, mins[1:]):
            best = min(best, b - a)
        return best
