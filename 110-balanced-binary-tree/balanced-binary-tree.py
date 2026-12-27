from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # Iterative post-order (a skewed tree would overflow recursion); each
        # node's height is computed once, so O(n) overall.
        height = {None: 0}
        stack = [(root, False)]
        while stack:
            node, expanded = stack.pop()
            if node is None:
                continue
            if not expanded:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))
            else:
                l, r = height[node.left], height[node.right]
                if abs(l - r) > 1:
                    return False
                height[node] = 1 + max(l, r)
        return True
