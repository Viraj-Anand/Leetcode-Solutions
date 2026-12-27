import heapq
from typing import List


class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        # two heaps (max-heap lo, min-heap hi) with lazy deletion
        lo, hi = [], []  # lo stores negated values
        delayed = {}
        lo_size = hi_size = 0  # sizes excluding lazily deleted items

        def prune(heap, sign):
            while heap:
                v = sign * heap[0]
                if delayed.get(v, 0):
                    delayed[v] -= 1
                    heapq.heappop(heap)
                else:
                    break

        def balance():
            nonlocal lo_size, hi_size
            if lo_size > hi_size + 1:
                heapq.heappush(hi, -heapq.heappop(lo))
                lo_size -= 1
                hi_size += 1
                prune(lo, -1)
            elif lo_size < hi_size:
                heapq.heappush(lo, -heapq.heappop(hi))
                lo_size += 1
                hi_size -= 1
                prune(hi, 1)

        def add(x):
            nonlocal lo_size, hi_size
            if not lo or x <= -lo[0]:
                heapq.heappush(lo, -x)
                lo_size += 1
            else:
                heapq.heappush(hi, x)
                hi_size += 1
            balance()

        def remove(x):
            nonlocal lo_size, hi_size
            delayed[x] = delayed.get(x, 0) + 1
            if x <= -lo[0]:
                lo_size -= 1
                if x == -lo[0]:
                    prune(lo, -1)
            else:
                hi_size -= 1
                if hi and x == hi[0]:
                    prune(hi, 1)
            balance()

        def median():
            if k % 2:
                return float(-lo[0])
            return (-lo[0] + hi[0]) / 2

        for x in nums[:k]:
            add(x)
        res = [median()]
        for i in range(k, len(nums)):
            add(nums[i])
            remove(nums[i - k])
            res.append(median())
        return res
