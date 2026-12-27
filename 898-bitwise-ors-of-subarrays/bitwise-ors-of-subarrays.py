from typing import List


class Solution:
    def subarrayBitwiseORs(self, arr: List[int]) -> int:
        # cur = distinct ORs of subarrays ending at the current index;
        # it has at most ~30 values since each OR only adds bits.
        seen = set()
        cur = set()
        for x in arr:
            cur = {x | y for y in cur} | {x}
            seen |= cur
        return len(seen)
