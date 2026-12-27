from typing import List

# Definition for a Node.
# class Node:
#     def __init__(self, val=None, children=None):
#         self.val = val
#         self.children = children
class Solution:
    def postorder(self, root: "Node") -> List[int]:
        # Reverse of (node, children right-to-left) preorder is the postorder.
        out = []
        stack = [root] if root is not None else []
        while stack:
            node = stack.pop()
            out.append(node.val)
            stack.extend(node.children or [])
        return out[::-1]
