from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        cells = []  # (col, row, val)
        stack = [(root, 0, 0)]
        while stack:
            node, row, col = stack.pop()
            if node is None:
                continue
            cells.append((col, row, node.val))
            stack.append((node.left, row + 1, col - 1))
            stack.append((node.right, row + 1, col + 1))
        cells.sort()  # by column, then row, then value
        res = []
        prev_col = None
        for col, _, val in cells:
            if col != prev_col:
                res.append([])
                prev_col = col
            res[-1].append(val)
        return res
