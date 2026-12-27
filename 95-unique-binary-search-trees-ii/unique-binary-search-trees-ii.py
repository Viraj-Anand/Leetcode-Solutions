from functools import lru_cache
from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:
        # Pick each value as root; combine every left subtree of the smaller
        # values with every right subtree of the larger ones. Subtrees are
        # memoised by range and shared between results.
        @lru_cache(maxsize=None)
        def build(lo, hi):
            if lo > hi:
                return (None,)
            out = []
            for root in range(lo, hi + 1):
                for left in build(lo, root - 1):
                    for right in build(root + 1, hi):
                        out.append(TreeNode(root, left, right))
            return tuple(out)

        return list(build(1, n)) if n >= 1 else []
