from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        # O(log^2 n): if the leftmost and rightmost depths match, the subtree is
        # perfect (2^h - 1 nodes); otherwise recurse, and one side is always perfect.
        if not root:
            return 0
        lh = rh = 0
        node = root
        while node:
            lh += 1
            node = node.left
        node = root
        while node:
            rh += 1
            node = node.right
        if lh == rh:
            return (1 << lh) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
