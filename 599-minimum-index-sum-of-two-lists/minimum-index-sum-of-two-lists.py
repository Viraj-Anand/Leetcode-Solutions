from typing import List


class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        idx = {s: i for i, s in enumerate(list1)}
        best, res = float("inf"), []
        for j, s in enumerate(list2):
            i = idx.get(s)
            if i is None:
                continue
            if i + j < best:
                best, res = i + j, [s]
            elif i + j == best:
                res.append(s)
        return res
