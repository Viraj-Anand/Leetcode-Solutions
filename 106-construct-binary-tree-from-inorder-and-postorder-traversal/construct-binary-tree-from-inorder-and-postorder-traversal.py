from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        # The last postorder value is the root; its index in inorder splits the
        # left/right subtrees. Build the right subtree first because postorder
        # is consumed from the back (root, right, left).
        index = {v: i for i, v in enumerate(inorder)}
        post = len(postorder) - 1

        def build(lo: int, hi: int) -> Optional[TreeNode]:
            nonlocal post
            if lo > hi:
                return None
            val = postorder[post]
            post -= 1
            node = TreeNode(val)
            mid = index[val]
            node.right = build(mid + 1, hi)
            node.left = build(lo, mid - 1)
            return node

        return build(0, len(inorder) - 1)
