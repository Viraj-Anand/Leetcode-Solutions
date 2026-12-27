from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructFromPrePost(self, preorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        # Values are unique. preorder[1] is the root of the left subtree, whose
        # position in postorder tells the left subtree size.
        post_idx = {v: i for i, v in enumerate(postorder)}

        def build(pre_lo, pre_hi, post_lo):
            # builds from preorder[pre_lo:pre_hi] and postorder[post_lo:...]
            if pre_lo >= pre_hi:
                return None
            root = TreeNode(preorder[pre_lo])
            if pre_hi - pre_lo == 1:
                return root
            left_size = post_idx[preorder[pre_lo + 1]] - post_lo + 1
            root.left = build(pre_lo + 1, pre_lo + 1 + left_size, post_lo)
            root.right = build(pre_lo + 1 + left_size, pre_hi, post_lo + left_size)
            return root

        return build(0, len(preorder), 0)
