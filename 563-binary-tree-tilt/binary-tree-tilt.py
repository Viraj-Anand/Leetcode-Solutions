from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        # Iterative post-order: a node's subtree sum is ready once both children are.
        total = 0
        sums = {None: 0}
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if node is None:
                continue
            if done:
                left, right = sums[node.left], sums[node.right]
                total += abs(left - right)
                sums[node] = left + right + node.val
            else:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))
        return total
