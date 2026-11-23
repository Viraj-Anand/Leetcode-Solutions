from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Iterative post-order traversal (up to 3*10^4 nodes would overflow recursion).
        # best_down[node] = best downward path sum starting at node (may be negative).
        best = float('-inf')
        best_down = {}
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
                # A missing child is absent from the dict, so .get() returns 0.
                left = max(best_down.get(node.left, 0), 0)
                right = max(best_down.get(node.right, 0), 0)
                # Best path with `node` as its highest point.
                best = max(best, node.val + left + right)
                # Gain that can be extended upward through only one child.
                best_down[node] = node.val + max(left, right)
        return best
