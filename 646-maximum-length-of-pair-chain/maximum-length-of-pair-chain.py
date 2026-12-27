from typing import List


class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        # greedy: always take the pair that ends earliest
        count = 0
        end = float("-inf")
        for left, right in sorted(pairs, key=lambda p: p[1]):
            if left > end:
                count += 1
                end = right
        return count
