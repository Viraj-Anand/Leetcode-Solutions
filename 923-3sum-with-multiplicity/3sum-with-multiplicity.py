from collections import Counter
from typing import List


class Solution:
    def threeSumMulti(self, arr: List[int], target: int) -> int:
        MOD = 10**9 + 7
        cnt = Counter(arr)
        keys = sorted(cnt)
        total = 0
        for idx, x in enumerate(keys):
            for y in keys[idx:]:
                z = target - x - y
                if z < y or z not in cnt:
                    continue
                if x == y == z:
                    c = cnt[x]
                    total += c * (c - 1) * (c - 2) // 6
                elif x == y:
                    total += cnt[x] * (cnt[x] - 1) // 2 * cnt[z]
                elif y == z:
                    total += cnt[x] * (cnt[y] * (cnt[y] - 1) // 2)
                else:
                    total += cnt[x] * cnt[y] * cnt[z]
        return total % MOD
