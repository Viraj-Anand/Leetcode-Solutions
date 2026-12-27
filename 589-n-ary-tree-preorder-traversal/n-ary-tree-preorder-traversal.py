from typing import List

# Definition for a Node.
# class Node:
#     def __init__(self, val=None, children=None):
#         self.val = val
#         self.children = children
class Solution:
    def preorder(self, root: "Node") -> List[int]:
        out = []
        stack = [root] if root is not None else []
        while stack:
            node = stack.pop()
            out.append(node.val)
            # Push children reversed so the leftmost child is visited first.
            stack.extend(reversed(node.children or []))
        return out
