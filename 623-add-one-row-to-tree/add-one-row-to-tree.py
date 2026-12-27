from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
        if depth == 1:
            return TreeNode(val, left=root)
        # Level-by-level walk to the nodes at depth - 1 (iterative: no recursion limit issue).
        level = [root]
        for _ in range(depth - 2):
            level = [c for node in level for c in (node.left, node.right) if c]
        for node in level:
            node.left = TreeNode(val, left=node.left)
            node.right = TreeNode(val, right=node.right)
        return root
