from typing import List


class Solution:
    def removeStones(self, stones: List[List[int]]) -> int:
        # Union rows and columns (columns offset so they never collide with rows).
        # Each connected component can be reduced to one stone.
        parent = {}

        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for r, c in stones:
            parent[find(r)] = find(~c)
        return len(stones) - len({find(x) for x in parent})
