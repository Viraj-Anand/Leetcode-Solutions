from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        # Iterative (no recursion limit); merges into root1 and reuses root2's subtrees. O(min(n, m)) time.
        if root1 is None:
            return root2
        stack = [(root1, root2)]
        while stack:
            a, b = stack.pop()
            if b is None:
                continue
            a.val += b.val
            if a.left is None:
                a.left = b.left
            else:
                stack.append((a.left, b.left))
            if a.right is None:
                a.right = b.right
            else:
                stack.append((a.right, b.right))
        return root1
