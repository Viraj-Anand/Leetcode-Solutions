from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        # Prefix sums along the current root path: a downward path ending here
        # sums to target iff some ancestor prefix equals (current - target).
        # Iterative so a 1000-node chain cannot hit the recursion limit.
        count = 0
        seen = {0: 1}
        stack = [(root, 0, False)]
        while stack:
            node, acc, leaving = stack.pop()
            if node is None:
                continue
            if leaving:
                seen[acc] -= 1
                continue
            acc += node.val
            count += seen.get(acc - targetSum, 0)
            seen[acc] = seen.get(acc, 0) + 1
            stack.append((node, acc, True))
            stack.append((node.right, acc, False))
            stack.append((node.left, acc, False))
        return count
