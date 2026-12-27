from typing import List


class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        n = len(strs)
        # sorted_pair[i] is True once strs[i] < strs[i+1] is already decided.
        decided = [False] * (n - 1)
        deleted = 0
        for col in range(len(strs[0])):
            if any(not decided[i] and strs[i][col] > strs[i + 1][col] for i in range(n - 1)):
                deleted += 1
                continue
            for i in range(n - 1):
                if strs[i][col] < strs[i + 1][col]:
                    decided[i] = True
        return deleted
