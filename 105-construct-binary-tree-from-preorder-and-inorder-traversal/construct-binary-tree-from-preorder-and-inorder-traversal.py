from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Iterative O(n) rebuild. Values are unique (per the problem statement).
        # Preorder gives the next node to attach; inorder tells us when the
        # current left subtree is finished and we must switch to a right child.
        if not preorder:
            return None

        root = TreeNode(preorder[0])
        stack = [root]
        k = 0  # pointer into inorder
        for val in preorder[1:]:
            node = TreeNode(val)
            parent = stack[-1]
            if parent.val != inorder[k]:
                parent.left = node
            else:
                while stack and k < len(inorder) and stack[-1].val == inorder[k]:
                    parent = stack.pop()
                    k += 1
                parent.right = node
            stack.append(node)
        return root
