from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: Optional[TreeNode], x: int, y: int) -> bool:
        # Level-by-level BFS: x and y must appear on the same level with different parents.
        level = [(root, None)]
        while level:
            parents = {}
            nxt = []
            for node, parent in level:
                if node.val == x or node.val == y:
                    parents[node.val] = parent
                if node.left:
                    nxt.append((node.left, node))
                if node.right:
                    nxt.append((node.right, node))
            if len(parents) == 2:
                return parents[x] is not parents[y]
            if parents:  # found only one on this level, so depths differ
                return False
            level = nxt
        return False
