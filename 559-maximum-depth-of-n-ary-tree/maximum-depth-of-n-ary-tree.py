"""
# Definition for a Node.
class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children
"""


class Solution:
    def maxDepth(self, root: "Node") -> int:
        # Level-by-level BFS, so depth is not limited by the recursion limit.
        depth = 0
        level = [root] if root is not None else []
        while level:
            depth += 1
            level = [c for node in level for c in (node.children or [])]
        return depth
