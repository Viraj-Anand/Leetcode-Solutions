from collections import deque
from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCompleteTree(self, root: Optional[TreeNode]) -> bool:
        q = deque([root])
        # BFS: once a missing child is seen, no real node may follow.
        while q[0] is not None:
            node = q.popleft()
            q.append(node.left)
            q.append(node.right)
        return all(x is None for x in q)
