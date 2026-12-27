from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        # States: 0 = not covered, 1 = covered without camera, 2 = has camera.
        # Greedy post-order: put cameras on the parents of uncovered leaves.
        # Iterative post-order so deep trees cannot hit the recursion limit.
        state = {None: 1}
        cameras = 0
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if node is None:
                continue
            if not done:
                stack.append((node, True))
                stack.append((node.left, False))
                stack.append((node.right, False))
                continue
            kids = (state[node.left], state[node.right])
            if 0 in kids:
                state[node] = 2
                cameras += 1
            elif 2 in kids:
                state[node] = 1
            else:
                state[node] = 0
        if state[root] == 0:
            cameras += 1
        return cameras
