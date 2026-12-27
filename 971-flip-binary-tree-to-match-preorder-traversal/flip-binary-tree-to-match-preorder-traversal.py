from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flipMatchVoyage(self, root: Optional[TreeNode], voyage: List[int]) -> List[int]:
        flipped = []
        i = 0
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                continue
            if i >= len(voyage) or node.val != voyage[i]:
                return [-1]
            i += 1
            left, right = node.left, node.right
            if left and i < len(voyage) and left.val != voyage[i]:
                flipped.append(node.val)
                left, right = right, left
            stack.append(right)  # left is popped first
            stack.append(left)
        return flipped if i == len(voyage) else [-1]
