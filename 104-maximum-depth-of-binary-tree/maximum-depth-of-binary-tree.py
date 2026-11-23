from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Count levels breadth-first: iterative, so a 10^4-node skewed tree
        # cannot exceed Python's recursion limit.
        depth = 0
        level = [root] if root is not None else []
        while level:
            depth += 1
            level = [child for node in level
                     for child in (node.left, node.right) if child is not None]
        return depth
