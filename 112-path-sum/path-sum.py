from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        # Iterative DFS carrying the running sum; only root-to-leaf paths count.
        stack = [(root, 0)] if root is not None else []
        while stack:
            node, acc = stack.pop()
            acc += node.val
            if node.left is None and node.right is None:
                if acc == targetSum:
                    return True
                continue
            if node.left is not None:
                stack.append((node.left, acc))
            if node.right is not None:
                stack.append((node.right, acc))
        return False
