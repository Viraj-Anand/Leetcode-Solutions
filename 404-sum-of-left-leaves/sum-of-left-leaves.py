from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        # Iterative so very deep trees cannot exceed the recursion limit.
        total = 0
        stack = [(root, False)]
        while stack:
            node, is_left = stack.pop()
            if node is None:
                continue
            if node.left is None and node.right is None:
                if is_left:
                    total += node.val
                continue
            stack.append((node.left, True))
            stack.append((node.right, False))
        return total
