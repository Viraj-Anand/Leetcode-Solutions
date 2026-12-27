from collections import Counter
from typing import List


class Solution:
    def findLHS(self, nums: List[int]) -> int:
        cnt = Counter(nums)
        return max((c + cnt[v + 1] for v, c in cnt.items() if v + 1 in cnt), default=0)
