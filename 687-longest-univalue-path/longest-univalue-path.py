from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestUnivaluePath(self, root: Optional[TreeNode]) -> int:
        # Iterative post-order: down[node] = longest same-value chain going down from node.
        if root is None:
            return 0
        down = {}
        best = 0
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if not done:
                stack.append((node, True))
                if node.left:
                    stack.append((node.left, False))
                if node.right:
                    stack.append((node.right, False))
                continue
            left = right = 0
            if node.left and node.left.val == node.val:
                left = down[node.left] + 1
            if node.right and node.right.val == node.val:
                right = down[node.right] + 1
            down[node] = max(left, right)
            best = max(best, left + right)
        return best
