class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        # XOR leaves a 1 wherever the bits differ; clear the lowest set bit until none remain.
        d = x ^ y
        count = 0
        while d:
            d &= d - 1
            count += 1
        return count
