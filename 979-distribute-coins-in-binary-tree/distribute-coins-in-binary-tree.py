from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        # Each edge carries |excess of the subtree below it| coins. Iterative
        # post-order so a skewed tree cannot hit the recursion limit.
        moves = 0
        excess = {}
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if node is None:
                continue
            if not done:
                stack.append((node, True))
                stack.append((node.left, False))
                stack.append((node.right, False))
                continue
            left = excess.get(node.left, 0)
            right = excess.get(node.right, 0)
            moves += abs(left) + abs(right)
            excess[node] = node.val - 1 + left + right
        return moves
