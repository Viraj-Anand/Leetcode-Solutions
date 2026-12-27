from typing import Optional


class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        s = str(root.val)
        if root.left:
            s += "(" + self.tree2str(root.left) + ")"
            if root.right:
                s += "(" + self.tree2str(root.right) + ")"
        elif root.right:
            s += "()(" + self.tree2str(root.right) + ")"  # empty left must be kept
        return s
