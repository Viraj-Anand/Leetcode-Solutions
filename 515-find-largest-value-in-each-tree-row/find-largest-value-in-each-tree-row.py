class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        out = []
        level = [root] if root is not None else []
        while level:
            out.append(max(n.val for n in level))
            level = [c for n in level for c in (n.left, n.right) if c is not None]
        return out
