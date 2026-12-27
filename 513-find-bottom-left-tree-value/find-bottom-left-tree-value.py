class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        # Level-order BFS; remember the first node of each level.
        level = [root]
        result = root.val
        while level:
            result = level[0].val
            level = [c for n in level for c in (n.left, n.right) if c is not None]
        return result
