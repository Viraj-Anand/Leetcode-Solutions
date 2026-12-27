from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findMode(self, root: Optional[TreeNode]) -> List[int]:
        # Inorder traversal of a BST visits equal values consecutively, so a
        # running count of the current value is enough: O(n) time, no hash map.
        # Iterative so a degenerate (very deep) tree cannot hit the recursion limit.
        modes, best, count, prev = [], 0, 0, None
        stack, cur = [], root
        while stack or cur is not None:
            while cur is not None:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            count = count + 1 if cur.val == prev else 1
            prev = cur.val
            if count > best:
                best, modes = count, [cur.val]
            elif count == best:
                modes.append(cur.val)
            cur = cur.right
        return modes
