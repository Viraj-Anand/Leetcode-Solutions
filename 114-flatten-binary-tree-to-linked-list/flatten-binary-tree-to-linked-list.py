from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        # Morris-style: O(1) extra space. For each node with a left subtree,
        # hang the right subtree off the rightmost node of the left subtree,
        # then move the left subtree to the right.
        cur = root
        while cur:
            if cur.left:
                tail = cur.left
                while tail.right:
                    tail = tail.right
                tail.right = cur.right
                cur.right = cur.left
                cur.left = None
            cur = cur.right
