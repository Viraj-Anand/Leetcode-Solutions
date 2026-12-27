from typing import List


class Solution:
    def isSelfCrossing(self, distance: List[int]) -> bool:
        d = distance
        for i in range(3, len(d)):
            # segment i crosses segment i-3
            if d[i] >= d[i - 2] and d[i - 1] <= d[i - 3]:
                return True
            # segment i meets segment i-4 (i-1 and i-3 line up)
            if i >= 4 and d[i - 1] == d[i - 3] and d[i] + d[i - 4] >= d[i - 2]:
                return True
            # segment i crosses segment i-5
            if (i >= 5 and d[i - 2] >= d[i - 4] and d[i] + d[i - 4] >= d[i - 2]
                    and d[i - 1] <= d[i - 3] and d[i - 1] + d[i - 5] >= d[i - 3]):
                return True
        return False
