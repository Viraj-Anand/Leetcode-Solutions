from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        best = None
        # Carry the string built so far from the root downward, prepending each letter.
        stack = [(root, "")]
        while stack:
            node, suffix = stack.pop()
            if node is None:
                continue
            s = chr(ord("a") + node.val) + suffix
            if node.left is None and node.right is None:
                if best is None or s < best:
                    best = s
                continue
            stack.append((node.left, s))
            stack.append((node.right, s))
        return best if best is not None else ""
