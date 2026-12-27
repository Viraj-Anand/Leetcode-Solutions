import random
from typing import List


class Solution:
    def __init__(self, nums: List[int]):
        self.nums = nums

    def pick(self, target: int) -> int:
        # reservoir sampling: each matching index is kept with probability 1/count
        result, count = -1, 0
        for i, v in enumerate(self.nums):
            if v == target:
                count += 1
                if random.randrange(count) == 0:
                    result = i
        return result
