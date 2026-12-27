from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Level-order BFS with heap-style positions (children of p are 2p, 2p+1).
        # Positions are re-based to the level's first index so they stay small.
        if root is None:
            return 0
        best = 0
        level = [(root, 0)]
        while level:
            first = level[0][1]
            best = max(best, level[-1][1] - first + 1)
            nxt = []
            for node, pos in level:
                pos -= first
                if node.left is not None:
                    nxt.append((node.left, 2 * pos))
                if node.right is not None:
                    nxt.append((node.right, 2 * pos + 1))
            level = nxt
        return best
