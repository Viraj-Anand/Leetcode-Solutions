from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def allPossibleFBT(self, n: int) -> List[Optional[TreeNode]]:
        # Full binary trees only exist for odd n. Subtrees are shared between
        # results (allowed by the problem), so memoize by node count.
        memo = {1: [TreeNode(0)]}

        def build(k):
            if k % 2 == 0:
                return []
            if k not in memo:
                res = []
                for left in range(1, k - 1, 2):
                    for l in build(left):
                        for r in build(k - 1 - left):
                            res.append(TreeNode(0, l, r))
                memo[k] = res
            return memo[k]

        return build(n)
